import os

TEXT = "Humans ship better everyday apps because they can tell a bug users forgive from a betrayal they never come back from."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
