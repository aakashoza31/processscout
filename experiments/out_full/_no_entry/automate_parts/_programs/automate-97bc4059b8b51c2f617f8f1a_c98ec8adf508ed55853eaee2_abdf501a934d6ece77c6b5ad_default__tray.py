import math

import sand3d as s3d


def tray_alone():
    b0 = tray_body()
    return s3d.assembly("tray_alone", b0)


def tray_body():
    return s3d.group(
        "tray_body",
        s3d.transform(tray("tray"), x=0, y=0, z=125, rx=0, ry=0, rz=0),
    )


def tray(name, length=2000, width=1000, height=250, wall=50, floor=50, bore=50):
    outer = s3d.extrude(name, s3d.rect(length, width), height, both=True)
    cavity = s3d.extrude(
        "cavity", s3d.rect(length - 2 * wall, width - 2 * wall), height - floor, both=True
    )
    cavity = s3d.at(cavity, z=floor / 2)
    tray = s3d.cut(outer, cavity)
    s3d.hole(tray, bore, on=s3d.Frame((0, -width / 2, -height / 2), normal=(0, 1, 0)), depth=width)
    return tray
