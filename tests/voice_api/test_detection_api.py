import io
import math
import time

import numpy as np
import pytest
import requests
import soundfile as sf


def make_wav_bytes(seconds=1.5):
    sample_rate = 16000
    sample_count = int(sample_rate * seconds)
    time_axis = np.arange(sample_count) / sample_rate
    audio = 0.2 * np.sin(2 * np.pi * 440 * time_axis)

    buffer = io.BytesIO()
    sf.write(buffer, audio, sample_rate, format="WAV")
    return buffer.getvalue()


def post_audio(base_url, audio_bytes, case_name, metrics):
    started = time.perf_counter()

    response = requests.post(
        f"{base_url}/v1/detect",
        files={
            "file": (
                "test-audio.wav",
                audio_bytes,
                "audio/wav",
            )
        },
        timeout=20,
    )

    elapsed_ms = (time.perf_counter() - started) * 1000

    metrics.append({
        "case": case_name,
        "status_code": response.status_code,
        "response_time_ms": round(elapsed_ms, 2),
    })

    return response


@pytest.mark.voice_api
@pytest.mark.req("REQ-009")
def test_health_endpoint_reports_loaded_model(voice_api_server):
    response = requests.get(
        f"{voice_api_server}/health",
        timeout=10,
    )

    assert response.status_code == 200

    body = response.json()
    assert body["status"] == "ok"
    assert body["model_loaded"] is True
    assert "version" in body


@pytest.mark.voice_api
@pytest.mark.req("REQ-010")
def test_valid_audio_returns_detection_response(
    voice_api_server,
    voice_api_metrics,
):
    response = post_audio(
        voice_api_server,
        make_wav_bytes(seconds=1.5),
        "valid_audio",
        voice_api_metrics,
    )

    assert response.status_code == 200

    body = response.json()

    assert {
        "label",
        "score",
        "threshold",
        "duration_s",
        "model",
    }.issubset(body)

    assert body["label"] in {"bonafide", "spoof"}
    assert math.isfinite(body["score"])
    assert math.isfinite(body["threshold"])
    assert body["duration_s"] == pytest.approx(1.5, abs=0.02)
    assert isinstance(body["model"], dict)


@pytest.mark.voice_api
@pytest.mark.req("REQ-011")
def test_invalid_audio_returns_422(
    voice_api_server,
    voice_api_metrics,
):
    response = post_audio(
        voice_api_server,
        b"this is not a valid audio file",
        "invalid_audio",
        voice_api_metrics,
    )

    assert response.status_code == 422


@pytest.mark.voice_api
@pytest.mark.req("REQ-012")
def test_audio_below_minimum_duration_returns_422(
    voice_api_server,
    voice_api_metrics,
):
    response = post_audio(
        voice_api_server,
        make_wav_bytes(seconds=0.1),
        "audio_below_minimum_duration",
        voice_api_metrics,
    )

    assert response.status_code == 422
