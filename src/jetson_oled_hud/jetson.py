import shutil
import socket
from enum import Enum, auto
from functools import cache
from pathlib import Path


class JetsonModel(Enum):
    ORIN_NANO = auto()


@cache
def _paths(model: JetsonModel) -> dict[str, Path]:
    match model:
        case JetsonModel.ORIN_NANO:
            return {
                "cpu_temp": Path("/sys/class/thermal/thermal_zone0/temp"),
                "gpu_temp": Path("/sys/class/thermal/thermal_zone1/temp"),
                "gpu_load": Path("/sys/devices/platform/17000000.gpu/load"),
                "ram": Path("/proc/meminfo"),
            }


@cache
def get_model() -> JetsonModel:
    raw = (
        Path("/sys/firmware/devicetree/base/model").read_text().strip("\x00 \n").lower()
    )
    match raw:
        case s if "orin nano" in s:
            return JetsonModel.ORIN_NANO
        case _:
            raise ValueError(f"Unsupported Jetson model: {raw}")


def _read_int(path: Path) -> int:
    try:
        return int(path.read_text().strip())
    except (OSError, ValueError):
        return -1


def get_temperatures(model: JetsonModel) -> dict[str, float]:
    paths = _paths(model)
    cpu_raw = _read_int(paths["cpu_temp"])
    gpu_raw = _read_int(paths["gpu_temp"])
    return {
        "cpu": round(cpu_raw / 1000.0, 1) if cpu_raw >= 0 else -1.0,
        "gpu": round(gpu_raw / 1000.0, 1) if gpu_raw >= 0 else -1.0,
    }


def get_gpu_load(model: JetsonModel) -> float:
    raw = _read_int(_paths(model)["gpu_load"])
    return round(raw / 10.0, 1) if raw >= 0 else -1.0


def get_ram(model: JetsonModel) -> dict[str, float]:
    info: dict[str, int] = {}
    try:
        for line in _paths(model)["ram"].read_text().splitlines():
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
        return ""


def get_disk(path: str = "/") -> dict[str, float]:
    try:
        usage = shutil.disk_usage(path)
        total_gb = usage.total / (1024**3)
        used_gb = usage.used / (1024**3)
        return {
            "used_gb": round(used_gb, 1),
            "total_gb": round(total_gb, 1),
            "percent": round(
                (usage.used / usage.total * 100.0) if usage.total else 0.0, 1
            ),
        }
    except OSError:
        return {"used_gb": 0.0, "total_gb": 0.0, "percent": 0.0}
