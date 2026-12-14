import math

import sand3d as s3d


def fixed_pivot_brick_alone():
    b0 = fixed_pivot_brick_body()
    return s3d.assembly("fixed_pivot_brick_alone", b0)


def fixed_pivot_brick_body():
    return s3d.group(
        "fixed_pivot_brick_body",
        s3d.transform(fixed_pivot_brick("fixed_pivot_brick"), x=0, y=0, z=5.7, rx=0, ry=0, rz=0),
    )


def fixed_pivot_brick(
    name,
    w=15.6,
    h=11.4,
    stud_d=4.8,
    stud_h=1.8,
    wall=1.4,
    bore_d=2.8,
    bore_depth=0.9,
    tube_d=6,
    tube_bore=5,
):
    body_h = h - stud_h
    cavity_h = body_h - wall
    bottom = -h / 2
    top = bottom + body_h
    body = s3d.at(s3d.extrude(name, s3d.rect(w, w), body_h), z=bottom)
    body = hollow_body(body, w - 2 * wall, cavity_h, bottom)
    studs = s3d.extrude("stud", s3d.circle(stud_d), stud_h)
    studs = s3d.at(studs, on=s3d.ring(4, w / 4 * math.sqrt(2), start=45), z=top)
    body = s3d.join(body, studs)
    body = stud_recesses(body, bore_d, bore_depth, w / 4 * math.sqrt(2), bottom + cavity_h)
    tube = s3d.at(s3d.extrude("central_tube", s3d.circle(tube_d), cavity_h), z=bottom)
    tube = s3d.hole(tube, tube_bore)
    return s3d.join(body, tube)


def hollow_body(ob, width, depth, bottom):
    tool = s3d.at(s3d.extrude("underside", s3d.rect(width, width), depth), z=bottom)
    return s3d.cut(ob, tool)


def stud_recesses(ob, diameter, depth, radius, ceiling):
    frame = s3d.Frame((0, 0, ceiling), normal=(0, 0, -1))
    return s3d.hole(ob, diameter, depth=depth, on=s3d.ring(4, radius, start=45, on=frame))
