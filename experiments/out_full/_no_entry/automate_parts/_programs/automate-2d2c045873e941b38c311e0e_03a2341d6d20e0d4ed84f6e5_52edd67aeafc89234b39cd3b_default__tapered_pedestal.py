import math

import sand3d as s3d


def tapered_pedestal_alone():
    b0 = tapered_pedestal_body()
    return s3d.assembly("tapered_pedestal_alone", b0)


def tapered_pedestal_body():
    return s3d.group(
        "tapered_pedestal_body",
        s3d.transform(tapered_pedestal("tapered_pedestal"), x=0, y=0, z=450, rx=0, ry=0, rz=0),
    )


def tapered_pedestal(name, height=900, bottom_d=500, top_d=250, wall=15):
    taper = math.degrees(math.atan((bottom_d - top_d) * math.sqrt(3) / (4 * height)))
    outer = s3d.extrude(name, s3d.polygon(6, bottom_d), height, taper=taper, both=True)
    return open_core(outer, height, bottom_d, wall, taper)


def open_core(ob, height, diameter, wall, taper):
    core_d = diameter - 4 * wall / math.sqrt(3)
    tool = s3d.extrude("core", s3d.polygon(6, core_d), height, taper=taper, both=True)
    return s3d.cut(ob, tool)
