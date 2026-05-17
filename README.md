# Device Name Changer

Change your device name easily to protect yourself from hackers. Works on **Windows PC**, **Linux**, and **Termux (Android)**.

## Features

- **Change Device Name** – Rename your device across platforms
- **View Current Name** – Display your current device hostname
- **Cross-Platform** – Windows, Linux, Termux (Android)
- **Red Banner UI** – Clean terminal interface

## Screenshot

```
    ******         *          *      *****   *   *   *****   *****
    *             * *        * *     *    *  *   *   *       *
    *****   ***  *****  ***  *   *   *****   *   *   *****   *****
    *      *   *  *    *   * *****   *       *   *       *       *
    *       ***   *     ***  *   *   *        ***    *****   *****

    ==========[ Device Name Changer - Protect From Hackers ]==========
              Works on PC (Windows/Linux) and Termux (Android)
```

## Installation

### Windows

```bash
python device_changer.py
```

Or double-click `run_device_changer.bat`.

### Linux

```bash
python3 device_changer.py
```

### Termux (Android)

```bash
pkg install python
python device_changer.py
```

## Usage

```
[1] Change Device Name
[2] View Current Device Name
[0] Exit
```

### Changing Your Name

1. Select option **1**
2. Enter your new device name
3. **Windows** – Reboot required after change (run as Administrator)
4. **Linux** – Run with `sudo` for persistent change
5. **Termux** – Requires root or use `proot` for persistent change

## Requirements

- Python 3.6+
- **Windows**: Administrator privileges to change hostname
- **Linux**: `sudo` for persistent hostname change
- **Termux**: Root or `proot` for persistent change

## Why Change Your Device Name?

Hackers often target devices by their network hostname. Changing your device name regularly makes it harder to be identified and targeted on public networks.
