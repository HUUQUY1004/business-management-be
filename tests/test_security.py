import pytest
from jwt import InvalidTokenError

from app.core.security import (
    create_access_token,
    create_refresh_token,
    decode_token,
    hash_password,
    verify_password,
)


def test_password_roundtrip() -> None:
    hashed = hash_password("supersecret123")
    assert hashed != "supersecret123"
    assert verify_password("supersecret123", hashed)
    assert not verify_password("wrong-password", hashed)


def test_verify_password_with_garbage_hash() -> None:
    assert not verify_password("anything", "not-a-bcrypt-hash")


def test_access_token_carries_subject() -> None:
    token = create_access_token("user-123")
    claims = decode_token(token, expected_type="access")
    assert claims["sub"] == "user-123"
    assert claims["type"] == "access"


def test_token_type_is_enforced() -> None:
    refresh = create_refresh_token("user-123")
    with pytest.raises(InvalidTokenError):
        decode_token(refresh, expected_type="access")
