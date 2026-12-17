import time
from importlib import import_module
from pathlib import Path

from fire import Fire

DEFAULT_FONTS = Path(__file__).parent.parent.parent / "fonts"


def main(
    display: str,
    mode: str,
    fonts: str | Path = DEFAULT_FONTS,
    bus: int = 7,
    address: int = 0x3C,
    interval: float = 0.5,
) -> None:
    """Run the Jetson OLED HUD display loop.

    Args:
        display: Display driver module to load (e.g., "ssd1306").
        mode: Path to the display configuration JSON file (e.g., "./displays/normal.json").
        fonts: Path to the fonts directory. Defaults to "./fonts".
        bus: I2C bus number. Defaults to 7.
        address: I2C device address. Defaults to 0x3C.
        interval: Refresh interval in seconds. Defaults to 0.5.
    """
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
