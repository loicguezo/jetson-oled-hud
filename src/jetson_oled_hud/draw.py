from pathlib import Path

from PIL import ImageFont
from PIL.ImageDraw import ImageDraw

from jetson_oled_hud import jetson

MODE_HIDDEN = (0, None, "none")
MODE_BAR = (2, "bar")

ICONS: dict[str, str] = {
    "CPU": "\uf2db",
    "GPU": "\uf2db",
    "RAM": "\uf538",
    "DISK": "\uf7c2",
    "TEMP": "\uf491",
    "IP": "\uf1eb",
}

LABELS = {
    "CPU": "CPU",
    "GPU": "GPU",
    "RAM": "RAM",
    "DISK": "DSK",
    "TEMP": "TMP",
    "IP": "IP",
}


def load_font(pathname: str, size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    try:
        return ImageFont.truetype(pathname, size)
    except OSError:
        return ImageFont.load_default()


def collect_metrics() -> dict[str, tuple[float, str]]:
    model = jetson.get_model()
    temps = jetson.get_temperatures(model)
    gpu_load = jetson.get_gpu_load(model)
    ram = jetson.get_ram(model)
    disk = jetson.get_disk()
    ip = jetson.get_ip()

    cpu_temp = temps.get("cpu", -1.0)
    ram_pct = ram.get("percent", -1.0)
    disk_pct = disk.get("percent", -1.0)

    return {
        "CPU": (cpu_temp, f"{cpu_temp:.1f}%"),
        "GPU": (gpu_load, f"{gpu_load:.1f}%"),
        "RAM": (ram_pct, f"{ram_pct:.1f}%"),
        "DISK": (disk_pct, f"{disk_pct:.1f}%"),
        "TEMP": (cpu_temp, f"{cpu_temp:.1f}C"),
        "IP": (0.0, ip or "N/A"),
    }


def draw_line(
    d: ImageDraw,
    x0: int,
    y0: int,
    x1: int,
    y1: int,
    val: float,
) -> None:
    if x1 <= x0 + 2 or y1 <= y0 + 2:
        return
    d.rectangle((x0, y0, x1, y1), outline=255, fill=0)
    if val < 0:
        return
    fill_w = int((x1 - x0 - 2) * (min(100.0, val) / 100.0))
    if fill_w > 0:
        d.rectangle((x0 + 1, y0 + 1, x0 + 1 + fill_w, y1 - 1), fill=255)
