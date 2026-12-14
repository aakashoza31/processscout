import math

import sand3d as s3d


def pentagonal_panel_alone():
    b0 = pentagonal_panel_body()
    return s3d.assembly("pentagonal_panel_alone", b0)


def pentagonal_panel_body():
    return s3d.group(
        "pentagonal_panel_body",
        s3d.transform(pentagonal_panel("pentagonal_panel"), x=0, y=0, z=6.35, rx=0, ry=0, rz=0),
    )


def pentagonal_panel(name, w=82.2, d=78.17, h=12.7, draft=32):
    radius = w / (2 * math.cos(math.radians(18)))
    panel = s3d.extrude(name, s3d.polygon(5, 2 * radius), h, taper=draft)
    return s3d.at(panel, rz=270, y=radius - d / 2, z=-h / 2)
