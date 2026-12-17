import socket
from pathlib import Path

THERMAL_PATH = Path("/sys/class/thermal")
PLATFORM_PATH = Path("/sys/devices/platform")


def find_thermal_zones() -> dict[str, Path]:
    zones: dict[str, Path] = {}
    if not THERMAL_PATH.exists():
        return zones

    for zone in THERMAL_PATH.glob("thermal_zone*"):
        type_file = zone / "type"
        temp_file = zone / "temp"
        if type_file.exists() and temp_file.exists():
            try:
                name = type_file.read_text().strip().lower()
                zones[name] = temp_file
            except OSError:
                continue
    return zones


def find_gpu_load_path() -> Path | None:
    if not PLATFORM_PATH.exists():
        return None
    for pattern in ("*.gpu/load", "*.ga10b/load", "gpu.*/load"):
        matches = list(PLATFORM_PATH.glob(pattern))
        if matches:
            return matches[0]
    return None


def get_temperatures(zones: dict[str, Path]) -> dict[str, float]:
    temps: dict[str, float] = {}
    for name, temp_file in zones.items():
        try:
            temps[name] = round(int(temp_file.read_text().strip()) / 1000.0, 1)
        except (OSError, ValueError):
            continue
    return temps


def get_gpu_load(gpu_path: Path | None) -> float:
    if not gpu_path:
        return -1.0
    try:
        return round(int(gpu_path.read_text().strip()) / 10.0, 1)
    except (OSError, ValueError):
        return -1.0


def get_ram() -> dict[str, float]:
    info: dict[str, int] = {}
    try:
        for line in Path("/proc/meminfo").read_text().splitlines():
            key, val = line.split(":", 1)
            info[key.strip()] = int(val.strip().split()[0])
        total_kb = info.get("MemTotal", 0)
        used_kb = total_kb - info.get("MemAvailable", 0)
        return {
            "used_gb": round(used_kb / (1024 * 1024), 2),
            "total_gb": round(total_kb / (1024 * 1024), 2),
            "percent": round((used_kb / total_kb * 100.0) if total_kb else 0.0, 1),
        }
    except (OSError, ValueError):
        return {"used_gb": 0.0, "total_gb": 0.0, "percent": 0.0}


def get_ip() -> str:
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("8.8.8.8", 80))
            return s.getsockname()[0]
    except OSError:
        return "N/A"
