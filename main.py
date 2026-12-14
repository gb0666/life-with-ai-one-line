import os

ENTRY = 'I asked my AI to remind me to sleep early. It scheduled the reminder for 2 AM, right on brand.'
LIMIT = 140

def main():
    if not ENTRY.strip():
        raise ValueError("entry is empty")
    if len(ENTRY) > LIMIT:
        raise ValueError(f"entry is {len(ENTRY)} chars, limit is {LIMIT}")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
