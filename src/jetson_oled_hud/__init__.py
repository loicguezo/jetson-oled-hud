import time
from importlib import import_module
from pathlib import Path

from fire import Fire

DEFAULT_FONTS = Path(__file__).parent.parent.parent / "fonts"
print(DEFAULT_FONTS)


def main(
    display: str,
    mode: str,
    fonts: str | Path = DEFAULT_FONTS,
    bus: int = 7,
    address: int = 0x3C,
    interval: float = 0.5,
) -> None:
    mod = import_module(f"jetson_oled_hud.{display}")
    screen = mod.init(mode, Path(fonts), bus, address)
    try:
        while True:
            screen.draw()
            time.sleep(interval)
    except KeyboardInterrupt:
        pass
    finally:
        screen.cleanup()


def init() -> None:
    Fire(main)


if __name__ == "__main__":
    init()
