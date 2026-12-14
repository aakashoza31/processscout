import math

import sand3d as s3d


def hatch_panel_alone():
    b0 = hatch_panel_body()
    return s3d.assembly("hatch_panel_alone", b0)


def hatch_panel_body():
    return s3d.group(
        "hatch_panel_body",
        s3d.transform(hatch_panel("hatch_panel"), x=0, y=0, z=25, rx=0, ry=0, rz=0),
    )


def hatch_panel(name, length=500, depth=25, height=50):
    panel = s3d.extrude(name, s3d.rect(length, depth), height, both=True)
    drill_holes(panel, length, depth)
    return panel


def drill_holes(panel, length, depth, bore=8, pitch=115):
    face = s3d.Frame(origin=(0, -depth / 2, 0), normal=(0, -1, 0), up=(0, 0, 1))
    s3d.hole(panel, bore, on=s3d.grid(3, 1, pitch, on=face))
    s3d.hole(panel, bore, on=[face.move(x=-105), face.move(x=-220)])
