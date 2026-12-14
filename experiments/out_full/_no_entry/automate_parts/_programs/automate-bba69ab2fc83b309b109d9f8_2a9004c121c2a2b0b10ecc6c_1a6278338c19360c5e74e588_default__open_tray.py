import math

import sand3d as s3d


def open_tray_alone():
    b0 = open_tray_body()
    return s3d.assembly("open_tray_alone", b0)


def open_tray_body():
    return s3d.group(
        "open_tray_body",
        s3d.transform(open_tray("open_tray"), x=0, y=0, z=45, rx=0, ry=0, rz=0),
    )


def open_tray(name, w=120, d=200, h=90, t=1.5, slope=0.25):
    tray = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    tray = s3d.shell(tray, t, open="top bottom")
    return trim_rim(tray, w, d, h, slope)


def trim_rim(tray, w, d, h, slope):
    rim_height = h / 2 - slope * (w + d) / 2
    plane = s3d.Frame(origin=(0, 0, rim_height), normal=(slope, -slope, 1))
    return s3d.split(tray, plane, keep="below")
