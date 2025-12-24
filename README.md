# PII / Sensitive Identifier Scrubber  
**Exercise A – Ashwam Backend Engineering Internship**

---

## Overview

This project implements a **rule-based PII (Personally Identifiable Information) scrubber** for synthetic medical journal entries.

The system reads journal entries from a JSONL file, detects sensitive identifiers using deterministic rules, and replaces them with **typed placeholders**, while preserving the medical context of the text.

The solution is intentionally **simple, conservative, and explainable**, focusing on correctness and safety rather than perfect recall.

---

## Input Format

- **Format:** JSON Lines (`.jsonl`)
- **One journal entry per line**

Each entry has the structure:

```json
{
  "entry_id": "j_001",
  "text": "Free-text medical journal entry"
}
```

---

## Output Format

- **Format:** JSON Lines (`.jsonl`)

Each output entry contains:

```json
{
  "entry_id": "j_001",
  "scrubbed_text": "...",
  "detected_spans": [
    {
      "type": "EMAIL",
      "start": 10,
      "end": 30,
      "confidence": 0.95
    }
  ],
  "types_found": ["EMAIL"],
  "scrubber_version": "v1"
}
```

---

## Detected Sensitive Identifiers

The scrubber detects the following categories using **regular expressions**:

- **EMAIL**
- **PHONE**
- **DATE OF BIRTH (DOB)**
- **APPOINTMENT / BOOKING / INVOICE IDs** (`APPT-`, `INV-`, `BKG-`)
- **INSURANCE IDs** (e.g., `BUPA-PL-998231`)
- **GOVERNMENT / HEALTH IDs** (SSN-like, Aadhaar-like, Medicare-like)
- **PERSON NAMES** (heuristic patterns only)
- **PROVIDERS / CLINICS**
- **ADDRESSES** (street-level only)

Each detected identifier includes its position in the original text and a confidence score.

---

## Design Choices & Tradeoffs

### Conservative Detection

The system is intentionally conservative to avoid false positives and preserve medical meaning.

Examples of content **not scrubbed**:
- Times (`10am`, `5pm`)
- Measurements (`400mg`, `120/80`)
- Step counts and distances
- Percentages (`12%`)
- URLs

---

### Heuristic Name Detection

Names are detected using simple, explainable patterns (e.g., `"Dr. First Last"`).

**Tradeoff:**
- Some valid names may not be detected  
- This avoids accidentally scrubbing non-PII words or partial names

---

### Partial Address Scrubbing

Only the **street portion** of addresses is scrubbed.

Example:

```
Flat 4B, 77 Lakeview Street, Pune 411001
→ Flat 4B, [ADDRESS], Pune 411001
```

This balances privacy protection with contextual clarity.

---

### Deterministic Behavior

- No ML models or external APIs are used
- Same input always produces the same output
- Overlapping matches are resolved deterministically
- Replacements are applied from **right to left** to avoid index issues

---

## Known Limitations

These limitations are **intentional and acceptable** for this exercise:

- Unicode punctuation (e.g., curly apostrophes) may reduce regex matches
- Single-token names (e.g., `"Dr Neha"`) may not be scrubbed
- URLs are not scrubbed
- The system does not aim for perfect recall

These tradeoffs favor safety, simplicity, and explainability.

---

## How to Run

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Scrubber

```bash
python cli.py --in journals.jsonl --out scrubbed.jsonl
```

---

## Tests

Basic tests are included to verify:
- Detection of emails, phones, and DOBs
- Avoidance of numeric false positives

Run tests using:

```bash
pytest
```

---

## Rationale

The goal of this exercise is not perfect PII detection, but to demonstrate:

- clear backend logic  
- safe handling of sensitive data  
- thoughtful engineering tradeoffs  
- maintainable and explainable code  

This implementation reflects how a production system could start with deterministic rules and evolve over time.

---

## Version

- **Scrubber version:** v1

