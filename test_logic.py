from logic import normalize_email

def test_normalize_email():
    assert normalize_email(" TEST@GMAIL.COM ") == "test@gmail.com"
    assert normalize_email("Adith@Gmail.com") == "adith@gmail.com"
    assert normalize_email("test@gmail.com") == "test@gmail.com"