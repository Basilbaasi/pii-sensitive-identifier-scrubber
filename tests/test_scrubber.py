import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from scrubber import scrub_text


def test_email_is_detected():
    text = "Email is anita.fake@gmail.com. Had cramps today."
    scrubbed_text, spans = scrub_text(text)

    assert len(spans) == 1
    assert spans[0]["type"] == "EMAIL"


def test_email_is_replaced():
    text = "Email is anita.fake@gmail.com. Had cramps today."
    scrubbed_text, _ = scrub_text(text)

    assert "[EMAIL]" in scrubbed_text
    assert "anita.fake@gmail.com" not in scrubbed_text


def test_health_text_is_preserved():
    text = "Email is anita.fake@gmail.com. Had cramps today."
    scrubbed_text, _ = scrub_text(text)

    assert "cramps" in scrubbed_text


def test_text_without_email_is_unchanged():
    text = "Had cramps today. Feeling anxious."
    scrubbed_text, spans = scrub_text(text)

    assert scrubbed_text == text
    assert spans == []
def test_phone_is_detected():
    text = "Call me at +61 412 345 678"
    _, spans = scrub_text(text)
    assert any(s["type"] == "PHONE" for s in spans)

def test_dob_is_detected():
    text = "DOB: 14/07/1984"
    _, spans = scrub_text(text)
    assert any(s["type"] == "DOB" for s in spans)

def test_address_is_detected():
    text = "Met her at 22 Bloomfield Rd."
    _, spans = scrub_text(text)
    assert any(s["type"] == "ADDRESS" for s in spans)

def test_numeric_false_positive_not_scrubbed():
    text = "Steps today: 6234"
    scrubbed, spans = scrub_text(text)
    assert spans == []
    assert "6234" in scrubbed
