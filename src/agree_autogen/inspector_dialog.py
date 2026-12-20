"""Dismiss the Inspector license notice for the process being validated."""
from __future__ import annotations

import ctypes
import subprocess
import sys
import time

try:
    if sys.platform != "win32":
        raise ImportError
    import psutil
    import win32con
    import win32gui
    import win32process
    from pywintypes import error as WindowError
except ImportError:
    HAS_WIN32 = False
else:
    HAS_WIN32 = True


def _matches_notice(text: str) -> bool:
    text = " ".join(text.casefold().split())
    return "license error" in text and "aadlinspector" in text and "demo mode" in text


def _read_control(hwnd: int) -> str:
    # GetWindowText does not expose another process's static control text.
    text = ctypes.create_unicode_buffer(2048)
    win32gui.SendMessageTimeout(hwnd, win32con.WM_GETTEXT, len(text), ctypes.addressof(text),
                                win32con.SMTO_ABORTIFHUNG, 150)
    return text.value


def _dismiss(hwnd: int, pid: int) -> bool:
    if win32process.GetWindowThreadProcessId(hwnd)[1] != pid or not win32gui.IsWindowVisible(hwnd):
        return True
    if win32gui.GetClassName(hwnd) != "#32770":
        return True
    labels, buttons = [], []

    def inspect(child, _):
        kind = win32gui.GetClassName(child).casefold()
        if kind == "static":
            labels.append(_read_control(child))
        elif kind == "button" and win32gui.GetDlgCtrlID(child) == win32con.IDOK:
            buttons.append(child)
        return True

    win32gui.EnumChildWindows(hwnd, inspect, None)
    if _matches_notice(" ".join(labels)) and len(buttons) == 1:
        button = buttons[0]
        if win32process.GetWindowThreadProcessId(button)[1] == pid:
            win32gui.PostMessage(button, win32con.BM_CLICK, 0, 0)
    return True


def _dismiss_notice(pid: int) -> None:
    try:
        root = psutil.Process(pid)
        processes = [root, *root.children(recursive=True)]
    except psutil.Error:
        return
    for process in processes:
        try:
            for thread in process.threads():
                win32gui.EnumThreadWindows(thread.id, _dismiss, process.pid)
        except (psutil.Error, WindowError, OSError):
            # The dialog or process may already have closed.
            continue


def run_inspector(command: list[str], timeout: float = 300) -> subprocess.CompletedProcess:
    kwargs = dict(stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                  text=True, encoding="utf-8", errors="replace")
    if not HAS_WIN32:
        return subprocess.run(command, timeout=timeout, **kwargs)
    deadline = time.monotonic() + timeout
    with subprocess.Popen(command, **kwargs) as process:
        try:
            while True:
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    raise subprocess.TimeoutExpired(command, timeout)
                try:
                    stdout, _ = process.communicate(timeout=min(0.5, remaining))
                    return subprocess.CompletedProcess(command, process.returncode, stdout=stdout)
                except subprocess.TimeoutExpired:
                    if process.poll() is None:
                        _dismiss_notice(process.pid)
        finally:
            if process.poll() is None:
                process.kill()
