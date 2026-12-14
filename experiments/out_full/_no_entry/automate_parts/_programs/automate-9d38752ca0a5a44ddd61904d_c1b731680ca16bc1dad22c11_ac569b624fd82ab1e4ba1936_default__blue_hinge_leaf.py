import math

import sand3d as s3d


def blue_hinge_leaf_alone():
    b0 = blue_hinge_leaf_body()
    return s3d.assembly("blue_hinge_leaf_alone", b0)


def blue_hinge_leaf_body():
    return s3d.group(
        "blue_hinge_leaf_body",
        s3d.transform(blue_hinge_leaf("blue_hinge_leaf"), x=0, y=0, z=22.19, rx=0, ry=0, rz=0),
    )


def blue_hinge_leaf(
    name,
    width=125,
    length=292,
    thickness=8,
    barrel_d=41,
    bore_d=25,
    barrel_len=54.4,
    hole_d=24,
    edge_r=2,
    plate_x=-23.34,
    plate_z=-9,
    barrel_x=63.66,
    pitch=116.8,
):
    plate = s3d.at(
        s3d.extrude(name, s3d.rect(width, length), thickness, both=True), x=plate_x, z=plate_z
    )
    plate = s3d.fillet(plate, edge_r)
    tongue_x = plate_x + width / 2
    roll = rolled_barrel(
        "roll", barrel_d, bore_d, barrel_len, barrel_x, tongue_x, plate_z, thickness
    )
    rolls = s3d.at(roll, on=s3d.grid(1, 2, 0, pitch))
    plate = s3d.join(plate, rolls)
    return mounting_holes(plate, hole_d, thickness, plate_x, length / 2 - 30, plate_z)


def rolled_barrel(name, d, bore, length, cx, edge, z, t):
    angle = -110
    end = 190
    outer = d / 2
    inner = bore / 2
    a = math.radians(angle)
    b = math.radians(end)
    profile = s3d.poly(
        [
            (edge, z - t / 2),
            (cx + outer * math.cos(a), outer * math.sin(a)),
            s3d.arc(center=(cx, 0), r=outer, start=angle, end=end),
            (cx + inner * math.cos(b), inner * math.sin(b)),
            s3d.arc(center=(cx, 0), r=inner, start=end, end=angle),
            (edge, z + t / 2),
        ]
    )
    return s3d.at(s3d.extrude(name, profile, length, both=True), rx=90)


def mounting_holes(ob, d, t, x, pitch, z):
    frame = s3d.Frame((x - t / 2, 0, z - t / 2), normal=(0, 0, -1))
    ob = s3d.hole(
        ob,
        d,
        on=s3d.grid(1, 2, 0, pitch * 2, on=frame),
        csk=(d + t, 2 * math.degrees(math.atan(0.5))),
    )
    return s3d.hole(
        ob,
        d,
        on=s3d.Frame((x - t * 4, 0, z - t / 2), normal=(0, 0, -1)),
        csk=(d + t, 2 * math.degrees(math.atan(0.5))),
    )
