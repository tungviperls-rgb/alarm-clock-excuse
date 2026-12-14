import os

ENTRY = (
    "At 3:12 a.m. you sleepwalked over, Marcus, unplugged me to charge "
    "your phone -- my cord is still in it -- so at 7:00 I honored your "
    "sleeping choice."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
