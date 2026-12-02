# Requirement traceability

| Req | Requirement | Test |
|---|---|---|
| REQ-001 | Valid user can log in and see the product list | tests/ui/test_login.py::test_valid_login_shows_products |
| REQ-002 | Locked-out user sees an error | tests/ui/test_login.py::test_locked_out_user_sees_error |
| REQ-003 | Wrong password is rejected | tests/ui/test_login.py::test_wrong_password_is_rejected |
| REQ-004 | Adding an item updates the cart badge | tests/ui/test_cart_checkout.py::test_add_item_updates_cart_badge |
| REQ-005 | User can complete checkout | tests/ui/test_cart_checkout.py::test_checkout_happy_path |
| REQ-006 | Post API returns the expected fields | tests/api/test_posts_api.py::test_get_post_has_expected_fields |
| REQ-007 | Missing post returns 404 | tests/api/test_posts_api.py::test_missing_post_returns_404 |
| REQ-008 | Creating a post returns 201 | tests/api/test_posts_api.py::test_create_post_returns_201 |
| REQ-009 | Voice detector health endpoint reports a loaded model | tests/voice_api/test_detection_api.py::test_health_endpoint_reports_loaded_model |
| REQ-010 | Valid audio upload returns a detection response | tests/voice_api/test_detection_api.py::test_valid_audio_returns_detection_response |
| REQ-011 | Invalid audio upload is rejected | tests/voice_api/test_detection_api.py::test_invalid_audio_returns_422 |
| REQ-012 | Audio below the minimum duration is rejected | tests/voice_api/test_detection_api.py::test_audio_below_minimum_duration_returns_422 |
