#!/usr/bin/env python3
"""
Device Name Changer - Protect yourself from hackers
by changing your device name easily across platforms.

Works on: Windows PC, Linux, Termux (Android)
"""

import os
import sys
import platform
import subprocess


RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
RESET = "\033[0m"
BOLD = "\033[1m"


def setup_encoding():
    """Force UTF-8 output on Windows to avoid Unicode errors."""
    if sys.platform.startswith("win"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def get_hostname():
    """Return current system hostname."""
    return platform.node()


def is_termux():
    """Check if running inside Termux (Android)."""
    home = os.environ.get("HOME", "")
    return "com.termux" in home.lower() or os.path.exists("/data/data/com.termux")


def is_windows():
    return sys.platform.startswith("win")


def is_linux():
    return sys.platform.startswith("linux")


def view_device():
    """Display current device information."""
    print(f"\n{GREEN}[+] Current Device Name:{RESET} {BOLD}{get_hostname()}{RESET}")
    if is_termux():
        try:
            r = subprocess.run(
                ["getprop", "ro.product.model"],
                capture_output=True, text=True, timeout=3
            )
            if r.stdout.strip():
                print(f"{GREEN}[+] Device Model:{RESET} {r.stdout.strip()}")
        except Exception:
            pass
    print()


def change_hostname_windows(new_name):
    """Change hostname on Windows via PowerShell."""
    try:
        r = subprocess.run(
            ["powershell", "-Command",
             f"Rename-Computer -NewName '{new_name}' -Force"],
            capture_output=True, text=True, timeout=30
        )
        if r.returncode == 0:
            print(f"{GREEN}[+] Hostname changed to '{new_name}'.{RESET}")
            print(f"{YELLOW}[!] Reboot your PC for changes to take effect.{RESET}")
            return True
        else:
            print(f"{RED}[-] Failed: {r.stderr.strip()}{RESET}")
            print(f"{YELLOW}[!] Run this script as Administrator.{RESET}")
            return False
    except Exception as e:
        print(f"{RED}[-] Error: {e}{RESET}")
        return False


def change_hostname_termux(new_name):
    """Change hostname in Termux (Android)."""
    try:
        r = subprocess.run(
            ["hostname", new_name],
            capture_output=True, text=True, timeout=5
        )
        if r.returncode == 0:
            print(f"{GREEN}[+] Hostname changed to '{new_name}'.{RESET}")
            print(f"{YELLOW}[!] May not persist after reboot without root.{RESET}")
            return True
        else:
            check = subprocess.run(
                ["getprop", "ro.secure"],
                capture_output=True, text=True, timeout=3
            )
            if check.stdout.strip() == "0":
                subprocess.run(
                    ["setprop", "net.hostname", new_name],
                    timeout=5
                )
                print(f"{GREEN}[+] Hostname set to '{new_name}' (root).{RESET}")
                return True
            else:
                print(f"{RED}[-] Cannot change hostname without root.{RESET}")
                print(f"{YELLOW}[!] Try: pkg install proot && termux-chroot{RESET}")
                return False
    except Exception as e:
        print(f"{RED}[-] Error: {e}{RESET}")
        return False


def change_hostname_linux(new_name):
    """Change hostname on standard Linux."""
    try:
        r = subprocess.run(
            ["hostnamectl", "set-hostname", new_name],
            capture_output=True, text=True, timeout=15
        )
        if r.returncode == 0:
            print(f"{GREEN}[+] Hostname changed to '{new_name}' on Linux.{RESET}")
            return True
        else:
            subprocess.run(["hostname", new_name], timeout=5)
            print(f"{GREEN}[+] Hostname temporarily changed to '{new_name}'.{RESET}")
            print(f"{YELLOW}[!] Run with 'sudo hostnamectl set-hostname {new_name}' to persist.{RESET}")
            print(f"{YELLOW}[!] Or edit /etc/hostname manually.{RESET}")
            return True
    except Exception as e:
        print(f"{RED}[-] Error: {e}{RESET}")
        return False


def change_hostname(new_name):
    """Validate name and dispatch to platform-specific handler."""
    if not new_name or not new_name.strip():
        print(f"{RED}[-] Name cannot be empty.{RESET}")
        return
    new_name = new_name.strip()
    if len(new_name) > 63:
        print(f"{RED}[-] Name too long (max 63 characters).{RESET}")
        return
    if not new_name.replace("-", "").replace("_", "").isalnum():
        print(f"{YELLOW}[!] Special characters might cause issues on some systems.{RESET}")

    print(f"{YELLOW}[*] Changing hostname to '{new_name}'...{RESET}")

    if is_windows():
        change_hostname_windows(new_name)
    elif is_termux():
        change_hostname_termux(new_name)
    elif is_linux():
        change_hostname_linux(new_name)
    else:
        print(f"{RED}[-] Unsupported OS: {platform.system()}{RESET}")


def show_banner():
    """Clear screen and print the red ASCII banner."""
    os.system("cls" if is_windows() else "clear")
    banner = f"""{RED}{BOLD}
    ******         *          *      *****   *   *   *****   *****
    *             * *        * *     *    *  *   *   *       *
    *****   ***  *****  ***  *   *   *****   *   *   *****   *****
    *      *   *  *    *   * *****   *       *   *       *       *
    *       ***   *     ***  *   *   *        ***    *****   *****
{RESET}
{RED}    ==========[ Device Name Changer - Protect From Hackers ]=========={RESET}
{RED}              Works on PC (Windows/Linux) and Termux (Android){RESET}
"""
    print(banner)
    print(f"  {CYAN}[>] Current Device:{RESET} {BOLD}{get_hostname()}{RESET}\n")


def main():
    """Main program loop."""
    setup_encoding()
    while True:
        show_banner()
        print(f"  {RED}{BOLD}[1]{RESET} {CYAN}Change Device Name{RESET}")
        print(f"  {RED}{BOLD}[2]{RESET} {CYAN}View Current Device Name{RESET}")
        print(f"  {RED}{BOLD}[0]{RESET} {CYAN}Exit{RESET}")
        print(f"\n  {YELLOW}[?] Select: {RESET}", end="")

        try:
            choice = input().strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if choice == "1":
            print(f"\n{CYAN}Enter new device name: {RESET}", end="")
            try:
                name = input().strip()
            except (EOFError, KeyboardInterrupt):
                print(f"\n{YELLOW}Cancelled.{RESET}")
                continue
            if name:
                change_hostname(name)
            input(f"{YELLOW}Press Enter to continue...{RESET}")
        elif choice == "2":
            view_device()
            input(f"{YELLOW}Press Enter to continue...{RESET}")
        elif choice == "0":
            print(f"{GREEN}\nStay safe!{RESET}")
            break
        else:
            print(f"{RED}Invalid option. Please enter 1, 2, or 0.{RESET}")
            input(f"{YELLOW}Press Enter...{RESET}")


if __name__ == "__main__":
    main()
