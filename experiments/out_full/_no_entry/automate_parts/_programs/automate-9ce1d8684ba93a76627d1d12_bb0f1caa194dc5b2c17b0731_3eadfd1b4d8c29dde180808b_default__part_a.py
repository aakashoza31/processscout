import math

import sand3d as s3d


def part_a_alone():
    b0 = part_a_body()
    return s3d.assembly("part_a_alone", b0)


def part_a_body():
    return s3d.group(
        "part_a_body",
        s3d.transform(part_a("part_a"), x=0, y=0, z=17.07, rx=0, ry=0, rz=0),
    )


def part_a(
    name,
    w=127.92,
    d=50.02,
    h=34.13,
    roof_left=-24.76,
    roof_right=18.82,
    sill=-13.26,
    wheel_pitch=97.6,
    wheel_d=18,
    recess=5,
    corner=3,
):
    bottom = -h / 2
    outline = s3d.poly(
        [
            (-w / 2, bottom - corner),
            (w / 2, bottom - corner),
            (w / 2, -5.19 + corner),
            (32.27, 1.14),
            (roof_right + corner, h / 2),
            (roof_left - corner, h / 2),
            (-39.21, 0.74),
            (-w / 2, -6.75 + corner),
        ],
        fillet=corner,
    )
    body = s3d.at(s3d.extrude(name, outline, d, both=True), rx=90)
    cross = s3d.poly(
        [
            (-d / 2, bottom - h),
            (d / 2, bottom - h),
            (d / 2, 1.74),
            (d / 2 - recess, h / 2),
            (-d / 2 + recess, h / 2),
            (-d / 2, 1.74),
        ],
        fillet=recess,
    )
    limit = s3d.at(s3d.extrude("roof slopes", cross, w * 2, both=True), rx=90, rz=90)
    s3d.intersect(body, limit)
    base_limit = s3d.extrude("base plane", s3d.rect(w * 2, d * 2), h, both=True)
    s3d.intersect(body, base_limit)
    wheel_recesses(body, d, sill, wheel_pitch, wheel_d, recess)
    return body


def wheel_recesses(body, width, height, pitch, diameter, depth):
    front = s3d.Frame((-0.95, -width / 2, height), normal=(0, -1, 0))
    back = s3d.Frame((-0.95, width / 2, height), normal=(0, 1, 0))
    s3d.hole(body, diameter, on=s3d.grid(2, 1, pitch, on=front), depth=depth)
    s3d.hole(body, diameter, on=s3d.grid(2, 1, pitch, on=back), depth=depth)
