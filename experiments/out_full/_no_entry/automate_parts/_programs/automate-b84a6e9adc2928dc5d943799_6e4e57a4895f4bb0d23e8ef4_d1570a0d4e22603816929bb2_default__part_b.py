import math

import sand3d as s3d


def part_b_alone():
    b0 = part_b_body()
    return s3d.assembly("part_b_alone", b0)


def part_b_body():
    return s3d.group(
        "part_b_body",
        s3d.transform(part_b("part_b"), x=0, y=0, z=15.75, rx=0, ry=0, rz=0),
    )


def part_b(
    name,
    length=91.86,
    width=45.88,
    height=31.5,
    base=-14.59,
    groove_start=-15.75,
    groove_end=29.25,
    groove_width=7,
    groove_depth=15,
    bore_d=7.5,
):
    nose = length / 2 - 6.3
    body = s3d.loft(
        name,
        s3d.station(-length / 2, 0.2, 0.2),
        s3d.station(-35, 16, 17),
        s3d.station(-25, 28, 27),
        s3d.station(-15, 39, 34),
        s3d.station(-5, 48, 39),
        s3d.station(5, 56, width - 2),
        s3d.station(15, 60, width - 0.5),
        s3d.station(25, 57, 41),
        s3d.station(30, 49, 35),
        s3d.station(34, 38, 28),
        s3d.station(37, 25, 19),
        s3d.station(nose, 0.2, 0.2),
    )
    body = s3d.at(body, ry=90, z=base)
    body = s3d.split(body, s3d.Frame((0, 0, base)), keep="above")
    underside_grooves(
        body, start=groove_start, end=groove_end, width=groove_width, depth=groove_depth, base=base
    )
    cross_bores(body, bore_d, base + 4.75)
    loop = s3d.at(s3d.torus("eye", 9, 3), x=nose - 0.4, z=base)
    ear = pointed_ear("ear", x=-15, y=11, z=0, h=11, w=7)
    other = s3d.transform(s3d.copy(ear), mirror="y")
    return s3d.join(body, loop, ear, other)


def pointed_ear(name, *, x, y, z, h, w):
    return s3d.at(
        s3d.loft(
            name,
            s3d.station(0, w, w),
            s3d.station(h / 2, w * 0.7, w / 2, x=-w / 4),
            s3d.station(h, 0.2, 0.2, x=-w / 2),
        ),
        x=x,
        y=y,
        z=z,
    )


def underside_grooves(ob, *, start, end, width, depth, base):
    frames = s3d.grid(
        1, 2, 0, width + 8, on=s3d.Frame(((start + end) / 2, 0, base), normal=(0, 0, -1))
    )
    return s3d.pocket(ob, s3d.rect(end - start, width), depth=depth, on=frames)


def cross_bores(ob, diameter, z):
    frames = s3d.grid(2, 1, 22.5, on=s3d.Frame((6.75, 4, z), normal=(0, 1, 0)))
    return s3d.hole(ob, diameter, depth=8, on=frames)
