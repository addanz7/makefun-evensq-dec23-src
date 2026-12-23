import os


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        tokens = f.read().split()
    # Parity comes from the last digit, so odd integers (however huge)
    # are never converted; even ones keep full exact precision.
    total = sum(int(token) ** 2 for token in tokens if not token[-1] & 1)
    with open("/output/" + name[:-2] + "out", "w") as f:
        f.write(str(total) + "\n")


if __name__ == "__main__":
    main()
