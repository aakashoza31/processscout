import math

import sand3d as s3d


def part_f_alone():
    b0 = part_f_body()
    return s3d.assembly("part_f_alone", b0)


def part_f_body():
    return s3d.group(
        "part_f_body",
        s3d.transform(part_f("part_f"), x=0, y=0, z=50.8, rx=0, ry=0, rz=0),
    )


def part_f(name, length=152.4, depth=142.72, height=101.6, tube=12.7, wall=1.5875):
    rail = s3d.at(
        s3d.extrude(name, s3d.rect(length, tube * 2), tube, both=True), z=height / 2 - tube / 2
    )
    rail = rail_bore(rail, length, tube, wall, height / 2 - tube / 2)
    s3d.hole(rail, wall * 2, on=s3d.grid(2, 1, length / 3).move(z=height / 2))
    leg = s3d.transform(splayed_leg(tube, wall, height, depth), x=length / 2 - tube / 2)
    pair = s3d.join(leg, s3d.transform(s3d.copy(leg), mirror="y"))
    return s3d.join(rail, pair, s3d.transform(s3d.copy(pair), mirror="x"))


def rail_bore(ob, length, tube, wall, z):
    tool = s3d.extrude(
        "rail opening", s3d.rect(tube - 2 * wall, tube * 2 - 2 * wall), length, both=True
    )
    return s3d.cut(ob, s3d.at(tool, ry=90, z=z))


def splayed_leg(tube, wall, height, depth):
    slope = math.tan(math.radians(30))
    outer = depth / 2
    upper = outer - height * slope
    width = tube / math.cos(math.radians(30))
    frame = s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1))
    profile = s3d.poly(
        [
            (upper - width, height / 2),
            (upper, height / 2),
            (outer, -height / 2),
            (outer - width, -height / 2),
        ]
    )
    leg = s3d.extrude("leg", profile, tube, both=True, on=frame)
    inset = wall / math.cos(math.radians(30))
    void = s3d.poly(
        [
            (upper - width + inset, height / 2),
            (upper - inset, height / 2),
            (outer - inset, -height / 2),
            (outer - width + inset, -height / 2),
        ]
    )
    tool = s3d.extrude("leg opening", void, tube - 2 * wall, both=True, on=frame)
    return s3d.cut(leg, tool)
