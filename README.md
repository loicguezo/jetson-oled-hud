# Jetson OLED HUD

A lightweight, modular OLED HUD displaying live system metrics (**CPU**, **GPU**, **TEMP**, **RAM**, **DISK** and **IP**) on NVIDIA Jetson boards.

## Installation

### Prerequisites

- Being root of your system.
- An NVIDIA Jetson board (other Linux hardware may work, though it is not guaranteed).
- [uv](https://docs.astral.sh/uv) installed to manage Python and dependencies automatically.

> To run it directly through systemd, install `uv` globally with root access:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sudo env UV_INSTALL_DIR="/usr/local/bin" sh
```

### Quick Start

```bash
git clone https://github.com/loicguezo/jetson-oled-hud.git
cd jetson-oled-hud
uv sync

# Only for ssd1306 displays
uv run jetson-oled-hud ssd1306 ./displays/normal.json
```

### Setup (systemd)

```bash
sudo git clone https://github.com/loicguezo/jetson-oled-hud.git /opt/jetson-oled-hud
cd /opt/jetson-oled-hud
sudo /usr/local/bin/uv sync
sudo systemctl enable --now /opt/jetson-oled-hud/jetson-oled-hud.service
```

## Options

```bash
uv run jetson-oled-hud <Display Driver> <Display Mode>
```

### Required

|      Argument      |           Description           |         Example          |
| :----------------: | :-----------------------------: | :----------------------: |
| `<Display Driver>` |  Display driver module to load  |        `ssd1306`         |
|  `<Display Mode>`  | Path to the display JSON config | `./displays/normal.json` |

### Optional

|     Flag     |  Default  |         Description         |
| :----------: | :-------: | :-------------------------: |
|  `--fonts`   | `./fonts` | Path to the fonts directory |
|   `--bus`    |    `7`    |         Bus number          |
| `--address`  |  `0x3C`   |     I2C device address      |
| `--interval` |   `0.5`   | Refresh interval in seconds |

## Tested Hardware

|    Architecture    |  Display  | Status |
| :----------------: | :-------: | :----: |
| `Jetson Orin Nano` | `ssd1306` |   ✅   |

## Contributing

Contributions are welcome! Feel free to open an issue or submit a pull request to add support for other displays, Jetson boards, metrics, or layout modes.
