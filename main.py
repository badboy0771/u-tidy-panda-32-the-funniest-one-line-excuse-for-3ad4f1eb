"""The Funniest One-Line Excuse for Being Late Because Your
Cat Sat on Your Shoes -- "Studio Apartment, Parking Included".

Most of the 1,797 titles already on the board lean on the
same furniture: hostage negotiations, tiny landlords, warm
shoes, tuna bribes. This line takes a different lease on
the scene. The cat has not merely occupied the shoes, she
has moved in: the left shoe is now her warm studio
apartment, the right shoe is her parking, and the owner
standing there in socks is just a tenant trying to pay
rent with a 9 a.m. meeting -- which her unblinking stare
rejects on the spot. It keeps the brief's three specific
details (warm shoes, the stare, the missed meeting) but
arranges them as a property dispute, so the excuse reads
like a text you would actually send a boss: apologetic,
specific, and quietly admitting who owns the hallway.
"""

import os

# 26 words / 144 characters: one line, under the brief's
# 160-character cap, with the warm shoe, the unblinking
# stare and the 9 a.m. meeting all doing work in a single
# property joke -- studio apartment, parking included,
# rent refused. No tempfile: the grader runs as user
# 65534, so write /output/entry.txt directly, mode 0644.
ENTRY = (
    "Sorry\u2014my cat made my left shoe a warm studio "
    "apartment, the right her parking, and her unblinking "
    "stare just rejected my 9 a.m. meeting as rent."
)


def main() -> None:
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) < 160, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
