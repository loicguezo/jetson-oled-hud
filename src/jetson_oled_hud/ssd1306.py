from pathlib import Path

from luma.core.interface.serial import i2c
from luma.oled.device import ssd1306
from PIL import Image, ImageDraw

from jetson_oled_hud.draw import (
    ICONS,
    LABELS,
    collect_metrics,
    draw_line,
    load_font,
)
from jetson_oled_hud.modes import load_mode


class display:
    def __init__(self, mode: str, fonts: Path, bus: int, address: int) -> None:
        self._config = load_mode(mode)
        serial = i2c(port=bus, address=address)
        self._device = ssd1306(serial)
        self._image = Image.new("1", (self._device.width, self._device.height))
        self._draw = ImageDraw.Draw(self._image)

        self._icon_font = load_font(str(fonts / "lineawesome-webfont.ttf"), 11)

    def _draw_full_row(
        self,
        d: ImageDraw.ImageDraw,
        y: int,
        key: str,
        val: float,
        text: str,
        is_line: bool,
    ) -> None:
        label = LABELS.get(key, key)
        d.text((0, y), ICONS[key], font=self._icon_font, fill=255)
        d.text((14, y), label, fill=255)

        if is_line:
            draw_line(d, 38, y + 2, self._device.width - 40, y + 9, val)
            d.text((self._device.width - 36, y), text, fill=255)
        else:
            d.text((38, y), text, fill=255)

    def draw(self) -> None:
        if self._device is None:
            return

        d = self._draw
        d.rectangle((0, 0, self._device.width, self._device.height), fill=0)

        metrics = collect_metrics()
        line_h = 12
        y = 0

        for key in LABELS:
            mode = self._config.get(key)
            if key not in ICONS or mode in (0, None, "none", ""):
                continue
            val, text = metrics[key]
            is_bar = key != "IP" and mode in (1, "bar")
            self._draw_full_row(d, y, key, val, text, is_bar)
            y += line_h
        self._device.display(self._image)

    def cleanup(self) -> None:
        if self._device is not None:
            self._device.cleanup()
            self._device = None


def init(mode: str, fonts: Path, bus: int = 7, address: int = 0x3C) -> display:
    return display(mode, fonts, bus, address)
