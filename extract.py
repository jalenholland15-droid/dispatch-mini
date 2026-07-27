"""
extract.py

Runs every fictional call transcript through an LLM and forces the
response into our IncidentReport schema using Structured Outputs.

Usage:
    python extract.py
"""

import json
import os
import time
from openai import OpenAI
from schemas import IncidentReport
from transcripts import CALLS

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

SYSTEM_PROMPT = """You are an information-extraction assistant for a FICTIONAL
emergency-call simulator. You are not making dispatch decisions and this is
not a real emergency system. Extract only what the caller actually said or
clearly implied. If something is not mentioned, mark it missing rather than
guessing. Never invent details, names, phone numbers, or addresses that were
not in the transcript."""


def extract_one(call_text: str) -> dict:
    response = client.responses.parse(
        model="gpt-4o-mini",
        input=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": call_text},
        ],
        text_format=IncidentReport,
    )
    return response.output_parsed.model_dump()


def main():
    results = []
    for call in CALLS:
        print(f"Extracting: {call['id']}...")
        start = time.time()
        try:
            data = extract_one(call["text"])
            latency_ms = round((time.time() - start) * 1000)
            results.append(
                {
                    "id": call["id"],
                    "transcript": call["text"],
                    "extracted": data,
                    "latency_ms": latency_ms,
                }
            )
        except Exception as e:
            results.append(
                {
                    "id": call["id"],
                    "transcript": call["text"],
                    "error": str(e),
                }
            )

    with open("results.json", "w") as f:
        json.dump(results, f, indent=2)

    print(f"\nDone. Wrote {len(results)} results to results.json")


if __name__ == "__main__":
    main()
