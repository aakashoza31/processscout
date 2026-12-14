import math

import sand3d as s3d


def part_b_alone():
    b0 = part_b_body()
    return s3d.assembly("part_b_alone", b0)


def part_b_body():
    return s3d.group(
        "part_b_body",
        s3d.transform(part_b("part_b"), x=0, y=0, z=28.8, rx=0, ry=0, rz=0),
    )


def part_b(
    name,
    width=146.5,
    depth=76.2,
    radius=82.55,
    centre_z=60.55,
    rim_z=28.8,
    rim_r=5.08,
    opening=50.8,
    bore_d=7.62,
    bore_z=-6.76,
):
    body = trough_blank(name, depth, radius, centre_z, rim_z, rim_r)
    cavity = trough_cavity("cavity", opening, width, rim_z, rim_r, depth)
    s3d.cut(body, cavity)
    s3d.hole(body, bore_d, on=s3d.Frame((0, 0, bore_z), normal=(0, 1, 0)))
    return body


def trough_blank(name, depth, radius, centre_z, rim_z, rim_r):
    corner_x = math.sqrt((radius - rim_r) ** 2 - (centre_z - rim_z + rim_r) ** 2)
    corner_z = rim_z - rim_r
    a = math.degrees(math.atan2(corner_z - centre_z, corner_x))
    outline = s3d.poly(
        [
            (-corner_x, rim_z),
            s3d.arc(center=(-corner_x, corner_z), r=rim_r, start=90, end=180 - a),
            s3d.arc(center=(0, centre_z), r=radius, start=180 - a, end=360 + a),
            s3d.arc(center=(corner_x, corner_z), r=rim_r, start=a, end=90),
            (-corner_x, rim_z),
        ]
    )
    ob = s3d.extrude(name, outline, depth, both=True)
    s3d.fillet(ob, rim_r, edges="top bottom")
    return s3d.at(ob, rx=90)


def trough_cavity(name, opening, width, rim_z, rim_r, depth):
    floor = s3d.spline(
        [
            (-width / 2, rim_z + rim_r),
            (-65, rim_z),
            (-50, 18),
            (-40, 9),
            (-30, 3),
            (-15, 0.5),
            (0, 0.5),
            (20, 3),
            (35, 10),
            (50, 21),
            (65, rim_z),
            (width / 2, rim_z + rim_r),
        ]
    )
    profile = s3d.poly(
        [(-width / 2, rim_z + rim_r), floor, (width / 2, rim_z * 2), (-width / 2, rim_z * 2)]
    )
    tool = s3d.at(s3d.extrude(name, profile, depth, both=True), rx=90)
    h = opening / 2
    z = rim_z - rim_r
    mouth = s3d.poly(
        [
            (-h, -rim_z),
            (h, -rim_z),
            (h, z),
            s3d.arc(center=(h + rim_r, z), r=rim_r, start=180, end=90),
            (h + rim_r, rim_z * 2),
            (-h - rim_r, rim_z * 2),
            (-h - rim_r, rim_z),
            s3d.arc(center=(-h - rim_r, z), r=rim_r, start=90, end=0),
        ]
    )
    limit = s3d.at(s3d.extrude("mouth", mouth, width * 2, both=True), rx=90, rz=90)
    return s3d.intersect(tool, limit)
