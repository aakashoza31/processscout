import math

import sand3d as s3d


def sliding_tray_alone():
    b0 = sliding_tray_body()
    return s3d.assembly("sliding_tray_alone", b0)


def sliding_tray_body():
    return s3d.group(
        "sliding_tray_body",
        s3d.transform(sliding_tray("sliding_tray"), x=0, y=0, z=11.61, rx=0, ry=0, rz=0),
    )


def sliding_tray(name, w=553.87, d=198.27, h=23.22):
    wall = (w + d) / 2 - (w + d) / 2 + 0.99
    blank = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    tray = s3d.shell(blank, wall, open="top")
    return tray
