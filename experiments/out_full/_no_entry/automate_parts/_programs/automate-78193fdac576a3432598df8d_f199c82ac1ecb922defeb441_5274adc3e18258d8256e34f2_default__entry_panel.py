import math

import sand3d as s3d


def entry_panel_alone():
    b0 = entry_panel_body()
    return s3d.assembly("entry_panel_alone", b0)


def entry_panel_body():
    return s3d.group(
        "entry_panel_body",
        s3d.transform(entry_panel("entry_panel"), x=0, y=0, z=50, rx=0, ry=0, rz=0),
    )


def entry_panel(name, width=320, depth=15, height=100):
    plate = s3d.extrude(name, s3d.rect(width, depth), height, both=True)
    arch = s3d.extrude(
        "arch cutter", s3d.ellipse(width * 0.38, height * 0.98), depth * 2, both=True
    )
    arch = s3d.at(arch, rx=90, z=-height / 2)
    lower = s3d.at(s3d.box("lower cutter", width * 0.38, depth * 2, height), z=-height)
    s3d.cut(plate, arch, lower)
    return plate
