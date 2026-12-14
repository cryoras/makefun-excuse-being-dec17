import os

# The joke owns the mistake instead of blaming traffic or another person,
# so it stays believable enough to actually send to a boss or teacher.
# "Successfully" is the dry twist: the safe place worked, just too well.
ENTRY = "Sorry, I'm 10 minutes late. I put my keys somewhere safe and successfully kept them safe from myself."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
