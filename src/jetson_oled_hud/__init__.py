from fire import Fire


def main(bus=7, address=0x3C):
    print(bus, hex(address))


def init():
    Fire(main)


if __name__ == "__main__":
    init()
