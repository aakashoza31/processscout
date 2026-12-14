import math

import sand3d as s3d


def part_b_alone():
    b0 = part_b_body()
    return s3d.assembly("part_b_alone", b0)


def part_b_body():
    return s3d.group(
        "part_b_body",
        s3d.transform(part_b("part_b"), x=0, y=0, z=63.62, rx=0, ry=0, rz=0),
    )


def part_b(
    name,
    w=216.14,
    d=50.14,
    h=127.25,
    wall=3.175,
    boss_d=25.64,
    boss_length=9.5,
    bevel=2.54,
    bore_d=6.35,
    curve_d=798.92,
    curve_y=419.43,
):
    fw = w - boss_d
    fh = h - boss_d
    body = s3d.extrude(name, s3d.rect(fw, d), fh, both=True)
    curved_front(body, curve_d, curve_y, w)
    mount = s3d.Frame((0, d / 2, 0), normal=(0, -1, 0), up=(0, 0, 1))
    frames = s3d.grid(2, 2, fw, fh, on=mount)
    pads = s3d.at(s3d.cylinder("pad", boss_d, boss_length), on=frames)
    taper = s3d.at(
        s3d.cone("bevel", boss_d, bevel, d2=boss_d - 2 * bevel), on=frames, z=boss_length
    )
    s3d.join(body, pads, taper)
    aperture(body, fw, fh, d, wall)
    s3d.hole(body, bore_d, on=frames)
    side_bores(body, fw, wall, bevel)
    flange_holes(body, fw, fh, d, wall)
    return body


def curved_front(ob, diameter, center_y, length):
    tool = s3d.extrude("front_radius", s3d.circle(diameter), length, both=True)
    s3d.cut(ob, s3d.at(tool, ry=90, y=center_y))


def aperture(ob, width, height, depth, wall):
    tool = s3d.extrude(
        "opening", s3d.rect(width - 2 * wall, depth + 2 * wall), height - 2 * wall, both=True
    )
    s3d.cut(ob, tool)


def side_bores(ob, width, wall, bevel):
    right = s3d.Frame((width / 2, -6.02, -25.4), normal=(1, 0, 0))
    left = s3d.Frame((-width / 2, -6.02, -25.4), normal=(-1, 0, 0))
    s3d.hole(ob, 4 * wall, on=right, csk=(4 * wall + 2 * bevel, 90))
    s3d.hole(ob, 4 * wall, on=left, csk=(4 * wall + 2 * bevel, 90))


def flange_holes(ob, width, height, depth, wall):
    top = s3d.Frame((0, -depth / 2 + 2 * wall, height / 2))
    s3d.hole(ob, wall * 1.5, on=s3d.grid(2, 1, width - 4 * wall, on=top))
