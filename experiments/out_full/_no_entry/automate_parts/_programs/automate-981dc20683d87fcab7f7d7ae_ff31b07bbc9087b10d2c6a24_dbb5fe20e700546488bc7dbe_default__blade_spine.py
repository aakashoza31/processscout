import math

import sand3d as s3d


def blade_spine_alone():
    b0 = blade_spine_body()
    return s3d.assembly("blade_spine_alone", b0)


def blade_spine_body():
    return s3d.group(
        "blade_spine_body",
        s3d.transform(blade_spine("blade_spine"), x=0, y=0, z=2.36, rx=0, ry=0, rz=0),
    )


def blade_spine(name, length=101.6, width=19.05, thickness=4.72, edge=0.5, corner=3.78):
    section = s3d.poly(
        [
            (-width / 2, -edge / 2),
            (width / 2, -thickness / 2),
            (width / 2, thickness / 2),
            (-width / 2, edge / 2),
        ]
    )
    frame = s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1))
    blade = s3d.extrude(name, section, length, both=True, on=frame)
    outline = s3d.poly(
        [
            (-length / 2, -width / 2),
            (length / 2, -width / 2),
            (length / 2, width / 2 - corner),
            s3d.arc(center=(length / 2 - corner, width / 2 - corner), r=corner, start=0, end=90),
            (-length / 2 + width, width / 2),
        ]
    )
    blank = s3d.extrude("outline", outline, thickness, both=True)
    return s3d.intersect(blade, blank)
