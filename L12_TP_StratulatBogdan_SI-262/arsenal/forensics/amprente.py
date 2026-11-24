# A1
MAGIC = {b"\x89PNG": "PNG", b"%PDF": "PDF", b"PK\x03\x04": "ZIP"}
def tip(head):
    for semnatura, nume in MAGIC.items():
        if head.startswith(semnatura):
            return nume
    return "necunoscut"
print(tip(b"\x89PNG\r\n"), tip(b"%PDF-1.4"), tip(b"text"))

# A2
import os, hashlib

def amprenta_fisier(cale):
    with open(cale, "rb") as f:      # "rb" = binar; with = inchide singur
        date = f.read()

    return {"nume": os.path.basename(cale),
            "tip": tip(date[:8]),
            "sha256": hashlib.sha256(date).hexdigest()[:16]}

print(amprenta_fisier("arsenal/forensics/probe/imagine.png"))

# A3
def scaneaza(folder):

    rez = []

    for nume in sorted(os.listdir(folder)):

        cale = os.path.join(folder, nume)

        if os.path.isfile(cale):

            rez.append(amprenta_fisier(cale))

    return rez


def main():
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("folder")
    args = parser.parse_args()

    for fisa in scaneaza(args.folder):
        nume = fisa["nume"]
        tip = fisa["tip"]
        sha256 = fisa["sha256"]

        print(f"{nume:14} {tip:11} {sha256}")


if __name__ == "__main__":
    main()

# Optional
def amprente_lenes(folder):
    for nume in sorted(os.listdir(folder)):
        cale = os.path.join(folder, nume)
        if os.path.isfile(cale):
            yield amprenta_fisier(cale)   # produce unul, apoi se opreste

# il folosesti ca pe o lista, dar calculeaza pe masura:
for fisa in amprente_lenes("arsenal/forensics/probe"):
    print(fisa["nume"], fisa["tip"])
