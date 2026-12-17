# Jetson OLED HUD

A lightweight, modular OLED HUD displaying live system metrics (**CPU**, **GPU**, **TEMP**, **RAM**, **DISK** and **IP**) on NVIDIA Jetson boards.

**Display Modes**:

|         `Normal`         |         `Compact`         |
| :----------------------: | :-----------------------: |
| `./displays/normal.json` | `./displays/compact.json` |
|  ![](./img/normal.jpeg)  |  ![](./img/compact.jpeg)  |

## How It Works

Two ready-to-use JSON layouts are already included in the `displays/` directory. You can easily customize what appears on the screen by editing an existing file or creating your own, then passing its path as `<Display Mode>`.

Each metric (`CPU`, `GPU`, `TEMP`, `RAM`, `DISK`, `IP`) supports three display modes:

| Mode       | Accepted Values           | Description                      |
| :--------- | :------------------------ | :------------------------------- |
| **Hidden** | `"none"`, `""`, `0`       | Hides the metric from the screen |
| **Bar**    | `"bar"`, `1`              | Displays a visual progress bar   |
| **Text**   | `"text"`, `2` (or higher) | Displays the raw text value      |

> I deliberately hid one of the six metrics because the SSD1306 screen is too small to display all six clearly.

**Example:**

```json
{
    "CPU": "bar",
    "GPU": "bar",
    "RAM": "bar",
    "DISK": "none",
    "TEMP": "text",
    "IP": "text"
}
```

## Installation

### Prerequisites

- Root access of your system (`sudo`).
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
