import os

ENTRY = "In 2009 I put 'learn Spanish' on my to-do list. Seventeen years, three phones and two moves later, the Duolingo owl has given up on me and now texts my mother instead."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
