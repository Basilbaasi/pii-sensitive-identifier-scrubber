import argparse
import json
from scrubber import scrub_text



def main():
    parser = argparse.ArgumentParser(description="PII Scrubber CLI")
    parser.add_argument("--in", dest="input_path", required=True)
    parser.add_argument("--out", dest="output_path", required=True)

    args = parser.parse_args()

    with open(args.input_path, "r", encoding="utf-8") as fin, \
         open(args.output_path, "w", encoding="utf-8") as fout:

        for line in fin:
            entry = json.loads(line)

            scrubbed_text, detected_spans = scrub_text(entry["text"])

            output = {
                "entry_id": entry["entry_id"],
                "scrubbed_text": scrubbed_text,
                "detected_spans": detected_spans,
                "types_found": list({s["type"] for s in detected_spans}),
                "scrubber_version": "v1"
            }


            fout.write(json.dumps(output, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
