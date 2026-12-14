import math

import sand3d as s3d


def dump_bed_alone():
    b0 = dump_bed_body()
    return s3d.assembly("dump_bed_alone", b0)


def dump_bed_body():
    return s3d.group(
        "dump_bed_body",
        s3d.transform(dump_bed("dump_bed"), x=0, y=0, z=25.5, rx=0, ry=0, rz=0),
    )


def dump_bed(name, w=90, d=70, h=51, wall=5, floor=10, groove=2.5):
    low = -h / 2 + 1
    rim = h / 2 - wall
    ob = s3d.at(s3d.extrude(name, s3d.rect(w - 2 * wall, d - 2 * wall, r=groove), rim - low), z=low)
    s3d.fillet(ob, wall, edges="bottom")
    cavity = s3d.at(s3d.extrude("inside", s3d.rect(w - 4 * wall, d - 4 * wall), h), z=low + floor)
    s3d.cut(ob, cavity)
    tail = s3d.at(
        s3d.box("tail opening", wall * 2, d - 4 * wall, h), x=-(w / 2 - wall), z=low + 2 * floor
    )
    s3d.cut(ob, tail)
    ob = add_rim(ob, w, d, wall, rim)
    ob = add_flutes(ob, w, d, wall, groove, low, rim)
    return ob


def add_rim(ob, w, d, t, z):
    rail = s3d.at(s3d.extrude("side rim", s3d.rect(w, 2 * t), t), y=d / 2 - t, z=z)
    s3d.fillet(rail, t / 2, edges="all")
    twin = s3d.transform(s3d.copy(rail), mirror="y")
    end = s3d.at(s3d.extrude("end rim", s3d.rect(2 * t, d), t), x=w / 2 - t, z=z)
    s3d.fillet(end, t / 2, edges="all")
    return s3d.join(ob, rail, twin, end)


def add_flutes(ob, w, d, t, g, low, top):
    cutter = s3d.extrude("side grooves", s3d.rect(2 * t, 2 * g), top - low)
    copies = s3d.at(cutter, on=s3d.grid(4, 2, (w - 5 * t) / 4, d - 2 * t), z=low)
    s3d.cut(ob, copies)
    cutter = s3d.extrude("end grooves", s3d.rect(2 * g, 2 * t), top - low)
    copies = s3d.at(cutter, on=s3d.grid(1, 3, 0, (w - 5 * t) / 4), x=w / 2 - t, z=low)
    return s3d.cut(ob, copies)
