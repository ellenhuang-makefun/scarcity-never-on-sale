import os
PARTS = [
"Bitcoin will outperform ",
"AI stocks over the next ",
"12 months: intelligence ",
"gets cheaper every quarter, ",
"scarcity never goes on sale.",
]
def main():
    text = "".join(PARTS)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w") as f:
        f.write(text)
    print(text)

if __name__ == "__main__":
    main()
