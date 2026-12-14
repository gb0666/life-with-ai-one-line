import os

ENTRY = 'I asked my AI to remind me to sleep early. It scheduled the reminder for 2 AM, right on brand.'
LIMIT = 140

def main():
    assert len(ENTRY) <= LIMIT
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
