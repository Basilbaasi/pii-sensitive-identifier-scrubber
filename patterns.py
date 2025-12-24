import re

EMAIL_REGEX = re.compile(
    r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
)

PHONE_REGEX = re.compile(
    r"""
    (?<!\w)                    # no letter/digit before
    (?:\+?\d{1,3}[\s-]?)?      # optional country code
    (?:\(?\d{3}\)?[\s-]?)      # area / mobile prefix (3 digits)
    \d{3}[\s-]?\d{3,4}         # remaining number blocks
    (?!\w)                     # no letter/digit after
    """,
    re.VERBOSE
)

DOB_REGEX = re.compile(
    r"""
    (?<!\d)                # no digit before
    (0[1-9]|[12][0-9]|3[01])  # day
    [/-]
    (0[1-9]|1[0-2])          # month
    [/-]
    (19|20)\d{2}             # year (1900–2099)
    (?!\d)                # no digit after
    """,
    re.VERBOSE
)

ID_REGEX = re.compile(
    r"""
    (?<!\w)                     # no letter/digit before
    (APPT|INV|BKG)              # allowed prefixes
    \s*-\s*                     # hyphen with optional spaces
    \d{4,8}                     # numeric ID part
    (?!\w)                      # no letter/digit after
    """,
    re.VERBOSE
)

INSURANCE_REGEX = re.compile(
    r"""
    (?<!\w)
    [A-Z]{2,5}                # insurer code (e.g., BUPA)
    -[A-Z]{1,3}               # plan code
    -\d{4,8}                  # numeric identifier
    (?!\w)
    """,
    re.VERBOSE
)
GOV_ID_REGEX = re.compile(
    r"""
    (?<!\w)
    (
        \d{3}-\d{2}-\d{4}          |   # SSN-like
        \d{4}\s\d{4}\s\d{4}        |   # Aadhaar-like
        \d{4}\s\d{5}\s\d           # Medicare-like
    )
    (?!\w)
    """,
    re.VERBOSE
)
NAME_REGEX = re.compile(
    r"""
    (?:
        Dr\.?\s+[A-Z][a-z]+(?:\s+[A-Z][a-z]+)+ |   # Dr. First Last
        Partner\s+[A-Z][a-z]+                   |   # Partner Rohan
        Patient:\s*[A-Z]\.\s*[A-Z][a-z]+         # Patient: S. Iyer
    )
    """,
    re.VERBOSE
)
PROVIDER_REGEX = re.compile(
    r"""
    (?<!\w)
    (?:(?<=\bat\s)|^)          # preceded by 'at ' OR start
    (
        [A-Z][a-zA-Z&]+
        (?:\s+[A-Z][a-zA-Z&]+)*
        \s+
        (Clinic|Hospital|Labs|IVF|Fertility)
    )
    (?=[,\.\s]|$)
    """,
    re.VERBOSE
)
ADDRESS_REGEX = re.compile(
    r"""
    (?<!\w)
    \d+\s+                                # house number
    [A-Z][a-zA-Z\s]+                     # street name
    (Road|Rd|Street|St|Lane|Ln|Avenue|Ave)
    (?=[,\.\s]|$)                        # boundary
    """,
    re.VERBOSE
)

