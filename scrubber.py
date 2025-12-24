
from patterns import *

def scrub_text(text: str):
    """
    Detect sensitive identifiers in the given text and replace them
    with typed placeholders.

    Returns:
        scrubbed_text (str): text with PII replaced
        detected_spans (list): metadata about detected identifiers
    """

    detected_spans = []
    scrubbed_text = text

    # ----------------------------
    # 1. Detect EMAIL addresses
    # ----------------------------
    for match in EMAIL_REGEX.finditer(text):
        start, end = match.span()

        detected_spans.append({
            "type": "EMAIL",
            "start": start,
            "end": end,
            "confidence": 0.95
        })

    # ----------------------------
    # 2. Detect PHONE numbers
    # ----------------------------
    for match in PHONE_REGEX.finditer(text):
        start, end = match.span()

        # Avoid short numeric false positives (e.g., 12%, 6234)
        if end - start < 7:
            continue

        detected_spans.append({
            "type": "PHONE",
            "start": start,
            "end": end,
            "confidence": 0.9
        })
    
    # ----------------------------
    # 3. Detect DATE OF BIRTH
    # ----------------------------
    for match in DOB_REGEX.finditer(text):
        start, end = match.span()

        detected_spans.append({
            "type": "DOB",
            "start": start,
            "end": end,
            "confidence": 0.95
        })




    # ----------------------------
    # 4. Detect APPOINTMENT / INVOICE / BOOKING IDs
    # ----------------------------
    for match in ID_REGEX.finditer(text):
        start, end = match.span()

        detected_spans.append({
            "type": "APPT_ID",
            "start": start,
            "end": end,
            "confidence": 0.95
        })


    # ----------------------------
    # 5. Detect INSURANCE IDs
    # ----------------------------
    for match in INSURANCE_REGEX.finditer(text):
        start, end = match.span()
        detected_spans.append({
            "type": "INSURANCE_ID",
            "start": start,
            "end": end,
            "confidence": 0.95
        })

    # ----------------------------
    # 6. Detect GOVERNMENT IDs
    # ----------------------------
    for match in GOV_ID_REGEX.finditer(text):
        start, end = match.span()
        detected_spans.append({
            "type": "GOV_ID",
            "start": start,
            "end": end,
            "confidence": 0.95
        })


    # ----------------------------
    # 7. Detect PERSON NAMES
    # ----------------------------
    for match in NAME_REGEX.finditer(text):
        start, end = match.span()
        detected_spans.append({
            "type": "NAME",
            "start": start,
            "end": end,
            "confidence": 0.8
        })

    # ----------------------------
    # 8. Detect PROVIDERS / CLINICS
    # ----------------------------
    for match in PROVIDER_REGEX.finditer(text):
        start, end = match.span()
        detected_spans.append({
            "type": "PROVIDER",
            "start": start,
            "end": end,
            "confidence": 0.8
        })

    # ----------------------------
    # 9. Detect ADDRESSES
    # ----------------------------
    for match in ADDRESS_REGEX.finditer(text):
        start, end = match.span()
        detected_spans.append({
            "type": "ADDRESS",
            "start": start,
            "end": end,
            "confidence": 0.8
        })



    # ------------------------------------------------
    # 3. Resolve overlaps (deterministic behavior)
    # ------------------------------------------------
    # Sort by start index, prefer longer spans if overlapping
    detected_spans.sort(
        key=lambda span: (span["start"], -(span["end"] - span["start"]))
    )

    resolved_spans = []
    last_end = -1

    for span in detected_spans:
        if span["start"] >= last_end:
            resolved_spans.append(span)
            last_end = span["end"]

    # ------------------------------------------------
    # 4. Replace detected spans from right to left
    # ------------------------------------------------
    for span in reversed(resolved_spans):
        placeholder = f"[{span['type']}]"
        scrubbed_text = (
            scrubbed_text[:span["start"]] +
            placeholder +
            scrubbed_text[span["end"]:]
        )

    return scrubbed_text, resolved_spans
