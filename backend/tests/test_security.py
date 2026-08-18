from app.core.security import hash_password, verify_password


def test_scrypt_password_hash_roundtrip() -> None:
    encoded = hash_password("a-strong-temporary-password")

    assert verify_password("a-strong-temporary-password", encoded)
    assert not verify_password("wrong-password", encoded)
