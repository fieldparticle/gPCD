import ctypes
from ctypes import wintypes
from pathlib import Path

import gbase.libconf


def _load_monitor_configuration():
    cfg_file = Path(__file__).resolve().parents[1] / "ParticleUtil.cfg"
    if not cfg_file.exists():
        return {}
    try:
        with cfg_file.open("r", encoding="utf-8") as handle:
            return gbase.libconf.load(handle)
    except (OSError, TypeError, ValueError):
        return {}


def load_preferred_monitor(default=1, config_key="preferred_simulation_monitor"):
    """Read a 1-based monitor number from the utility configuration."""
    try:
        return int(_load_monitor_configuration().get(config_key, default))
    except (TypeError, ValueError):
        return int(default)


def monitor_bounds():
    monitors = []

    if hasattr(ctypes, "windll"):
        user32 = ctypes.windll.user32

        class MONITORINFOEX(ctypes.Structure):
            _fields_ = [
                ("cbSize", wintypes.DWORD),
                ("rcMonitor", wintypes.RECT),
                ("rcWork", wintypes.RECT),
                ("dwFlags", wintypes.DWORD),
                ("szDevice", wintypes.WCHAR * 32),
            ]

        user32.GetMonitorInfoW.argtypes = [wintypes.HANDLE, ctypes.POINTER(MONITORINFOEX)]
        user32.GetMonitorInfoW.restype = wintypes.BOOL
        MONITORENUMPROC = ctypes.WINFUNCTYPE(
            wintypes.BOOL,
            wintypes.HANDLE,
            wintypes.HDC,
            ctypes.POINTER(wintypes.RECT),
            wintypes.LPARAM,
        )

        def callback(_monitor, _dc, rect, _data):
            info = MONITORINFOEX()
            info.cbSize = ctypes.sizeof(info)
            if user32.GetMonitorInfoW(_monitor, ctypes.byref(info)):
                name = info.szDevice.rsplit("\\", 1)[-1].upper()
                monitors.append((name, (
                    int(rect.contents.left), int(rect.contents.top),
                    int(rect.contents.right), int(rect.contents.bottom),
                )))
            return 1

        user32.EnumDisplayMonitors(0, 0, MONITORENUMPROC(callback), 0)

    # Windows Identify labels are not enumeration indices. An explicit device
    # order lets both renderers use the same mapping, including across Qt/SDL.
    order = _load_monitor_configuration().get("monitor_device_names", ())
    ranks = {str(name).upper(): index for index, name in enumerate(order)}
    monitors.sort(key=lambda item: ranks.get(item[0], len(ranks)))
    return [bounds for _name, bounds in monitors]


def preferred_monitor_rect(default_monitor=1, config_key="preferred_simulation_monitor"):
    bounds = monitor_bounds()
    if not bounds:
        return None
    index = load_preferred_monitor(default_monitor, config_key=config_key) - 1
    if index < 0:
        index = 0
    if index >= len(bounds):
        index = len(bounds) - 1
    return bounds[index]


def preferred_window_position(window_width=0, window_height=0, margin=0):
    rect = preferred_monitor_rect()
    if rect is None:
        return None
    left, top, right, bottom = rect
    width = max(0, int(window_width))
    height = max(0, int(window_height))
    x = left + int(margin)
    y = top + int(margin)
    if width > 0:
        x = min(x, max(left, right - width))
    if height > 0:
        y = min(y, max(top, bottom - height))
    return x, y
