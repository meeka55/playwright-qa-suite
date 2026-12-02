import os
import socket
import subprocess
import sys
import time
from pathlib import Path

import pytest
import requests

DETECTOR_ROOT = Path(
    os.getenv(
        "VOICE_DETECTOR_ROOT",
        Path(__file__).resolve().parents[3] / "voice-spoof-detector",
    )
).resolve()

DETECTOR_SRC = DETECTOR_ROOT / "src"

if not DETECTOR_SRC.is_dir():
    raise RuntimeError(
        f"Could not find the voice detector source at {DETECTOR_SRC}. "
        "Check that voice-spoof-detector is cloned beside playwright-qa-suite."
    )

sys.path.insert(0, str(DETECTOR_SRC))

from vsd import train
from vsd.synthetic import make_synthetic_asvspoof


@pytest.fixture(scope="session")
def voice_api_server(tmp_path_factory):
    work_dir = tmp_path_factory.mktemp("voice-api")
    corpus_dir = work_dir / "synthetic-corpus"
    model_path = work_dir / "test-model.joblib"

    # This synthetic corpus is for offline integration testing only.
    make_synthetic_asvspoof(corpus_dir, n_per_split=24)

    train.main([
        "--data-root", str(corpus_dir),
        "--backend", "logreg",
        "--n-jobs", "1",
        "--out", str(model_path),
    ])

    # Ask the operating system for an available local port.
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]

    base_url = f"http://127.0.0.1:{port}"

    env = os.environ.copy()
    env["VSD_MODEL_PATH"] = str(model_path)
    env["PYTHONPATH"] = (
        str(DETECTOR_SRC)
        + os.pathsep
        + env.get("PYTHONPATH", "")
    )

    log_path = work_dir / "uvicorn.log"
    log_file = log_path.open("w", encoding="utf-8")

    process = subprocess.Popen(
        [
            sys.executable,
            "-m",
            "uvicorn",
            "vsd.api:app",
            "--host", "127.0.0.1",
            "--port", str(port),
        ],
        cwd=DETECTOR_ROOT,
        env=env,
        stdout=log_file,
        stderr=subprocess.STDOUT,
        text=True,
    )

    try:
        deadline = time.monotonic() + 30

        while time.monotonic() < deadline:
            if process.poll() is not None:
                log_file.flush()
                details = log_path.read_text(encoding="utf-8")
                pytest.fail(
                    "Voice detector service exited during startup.\n"
                    f"Uvicorn log:\n{details}"
                )

            try:
                response = requests.get(
                    f"{base_url}/health",
                    timeout=1,
                )
                if response.status_code == 200:
                    break
            except requests.RequestException:
                pass

            time.sleep(0.25)
        else:
            process.terminate()
            process.wait(timeout=5)
            log_file.flush()
            details = log_path.read_text(encoding="utf-8")
            pytest.fail(
                "Voice detector service did not become ready within 30 seconds.\n"
                f"Uvicorn log:\n{details}"
            )

        yield base_url

    finally:
        if process.poll() is None:
            process.terminate()
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait(timeout=5)

        log_file.close()


@pytest.fixture(scope="session")
def voice_api_metrics():
    measurements = []
    yield measurements

    report_dir = Path("test-results")
    report_dir.mkdir(exist_ok=True)

    import json

    report = {
        "purpose": (
            "Local API integration measurements using synthetic test audio. "
            "Not a production performance benchmark or accuracy evaluation."
        ),
        "measurements": measurements,
    }

    (report_dir / "voice-api-validation.json").write_text(
        json.dumps(report, indent=2),
        encoding="utf-8",
    )
