import math

import sand3d as s3d


def toothed_rack_alone():
    b0 = toothed_rack_body()
    return s3d.assembly("toothed_rack_alone", b0)


def toothed_rack_body():
    return s3d.group(
        "toothed_rack_body",
        s3d.transform(toothed_rack("toothed_rack"), x=0, y=0, z=12, rx=0, ry=0, rz=0),
    )


def toothed_rack(
    name,
    length=224,
    depth=10,
    height=24,
    pitch=20,
    bore_d=8,
    slot_outer=18,
    slot_inner=12,
    rim=2,
    tab_length=12,
    mount_d=4,
):
    core_length = length - 2 * tab_length
    base = s3d.extrude(name, s3d.rect(core_length, depth), height, both=True)
    tab = s3d.at(
        s3d.extrude("ear", s3d.rect(tab_length, depth / 2), height / 2, both=True),
        x=(core_length + tab_length) / 2,
        y=-depth / 4,
        z=-height / 4,
    )
    s3d.join(base, tab, s3d.transform(s3d.copy(tab), mirror="x"))
    scallops(base, pitch, bore_d, depth)
    reliefs(base, pitch, slot_outer, slot_inner, height - 2 * rim, depth)
    mounting(base, core_length, tab_length, depth, height, mount_d)
    return base


def scallops(ob, pitch, diameter, depth):
    s3d.hole(ob, diameter, on=s3d.grid(10, 1, pitch, 0, on=s3d.Frame((0, depth / 2, 0))))


def reliefs(ob, pitch, outer, inner, height, depth):
    tool = s3d.extrude("annular_relief", s3d.circle(outer), height, both=True)
    s3d.hole(tool, inner)
    s3d.cut(ob, s3d.at(tool, on=s3d.grid(10, 1, pitch, 0, on=s3d.Frame((0, depth / 2, 0)))))


def mounting(ob, core_length, tab_length, depth, height, diameter):
    frame = s3d.Frame((0, 0, -height / 4), normal=(0, 1, 0))
    s3d.hole(
        ob, diameter, csk=(depth, 90), on=s3d.grid(2, 1, core_length + tab_length, 0, on=frame)
    )
