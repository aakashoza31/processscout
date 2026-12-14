import math

import sand3d as s3d


def part_d_alone():
    b0 = part_d_body()
    return s3d.assembly("part_d_alone", b0)


def part_d_body():
    return s3d.group(
        "part_d_body",
        s3d.transform(part_d("part_d"), x=0, y=0, z=27.61, rx=0, ry=0, rz=0),
    )


def part_d(
    name,
    length=237.44,
    width=41.28,
    height=55.23,
    neck_width=20,
    neck_top=-10.61,
    neck_bottom=-21.61,
    end_top=-7.61,
    pin_d=4,
    pin_left=-83.36,
    pin_right=84.14,
    pin_z=-19.61,
    bore_d=19.05,
    bore_length=50.8,
    bore_z=4.14,
):
    a = length / 2
    b = height / 2
    side = s3d.poly(
        [
            (-a, -b),
            (-a, b - 2),
            s3d.spline(
                [(-a, b - 2), (-100, b), (-83, b), (-65, 17), (-42, -1), (-25, neck_top)],
                tangents=((1, 0), (1, 0)),
            ),
            (58, neck_top),
            s3d.spline(
                [(58, neck_top), (70, end_top), (91, end_top), (106, -14), (a, -25)],
                tangents=((1, 0), (0, -1)),
            ),
            (a, -b),
            (78, -b),
            s3d.spline([(78, -b), (68, -25), (58, neck_bottom)], tangents=((-1, 0), (-1, 0))),
            (-25, neck_bottom),
            s3d.spline([(-25, neck_bottom), (-48, -25), (-67, -b)], tangents=((-1, 0), (-1, 0))),
        ]
    )
    ob = s3d.at(s3d.extrude(name, side, width, both=True), rx=90)
    plan = s3d.poly(
        [
            (-a, -16),
            s3d.spline(
                [(-a, -16), (-97, -width / 2), (-65, -width / 2), (-20, -neck_width / 2)],
                tangents=((1, -0.3), (1, 0)),
            ),
            (58, -neck_width / 2),
            s3d.spline(
                [(58, -neck_width / 2), (77, -width / 2), (94, -width / 2), (a, -6)],
                tangents=((1, 0), (1, 1)),
            ),
            (a, 6),
            s3d.spline(
                [(a, 6), (94, width / 2), (77, width / 2), (58, neck_width / 2)],
                tangents=((-1, 1), (-1, 0)),
            ),
            (-20, neck_width / 2),
            s3d.spline(
                [(-20, neck_width / 2), (-65, width / 2), (-97, width / 2), (-a, 16)],
                tangents=((-1, 0), (-1, -0.3)),
            ),
        ]
    )
    tool = s3d.extrude("plan", plan, height * 2, both=True)
    ob = s3d.intersect(ob, tool)
    cross_pin(ob, pin_d, pin_left, pin_z)
    cross_pin(ob, pin_d, pin_right, pin_z)
    s3d.hole(ob, bore_d, depth=bore_length, on=s3d.Frame((-a, 0, bore_z), normal=(-1, 0, 0)))
    return ob


def cross_pin(ob, diameter, x, z):
    return s3d.hole(ob, diameter, on=s3d.Frame((x, 0, z), normal=(0, 1, 0)))
