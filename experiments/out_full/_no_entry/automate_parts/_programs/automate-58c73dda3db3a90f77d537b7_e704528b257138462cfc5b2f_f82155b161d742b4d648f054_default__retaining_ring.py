import math

import sand3d as s3d


def retaining_ring_alone():
    b0 = retaining_ring_body()
    return s3d.assembly("retaining_ring_alone", b0)


def retaining_ring_body():
    return s3d.group(
        "retaining_ring_body",
        s3d.transform(retaining_ring("retaining_ring"), x=0, y=0, z=3.6, rx=0, ry=0, rz=0),
    )


def retaining_ring(
    name,
    thickness=0.64,
    outer_d=7.21,
    bore_d=5.71,
    hole_d=1.04,
    outer_y=-0.71,
    bore_y=-0.57,
    shoulder_y=2.67,
    shoulder_z=2.57,
    ear_y=3.67,
    ear_z=1.08,
    corner_d=1.27,
    hole_y=3.29,
    hole_pitch=1.66,
    gap=0.12,
):
    r = outer_d / 2
    cr = corner_d / 2
    tangent = math.degrees(math.atan2(shoulder_z, shoulder_y - outer_y))
    outline = s3d.poly(
        [
            s3d.arc((outer_y, 0), r, tangent, 360 - tangent),
            s3d.arc((shoulder_y, -shoulder_z), cr, 180 - tangent, 100),
            s3d.arc((ear_y, -ear_z), cr, 280, 360),
            (ear_y + cr, gap / 2),
            s3d.arc((ear_y, ear_z), cr, 0, 80),
            s3d.arc((shoulder_y, shoulder_z), cr, 260, 180 + tangent),
        ]
    )
    body = s3d.extrude(name, outline, thickness, both=True)
    body = bore_and_split(body, bore_d, bore_y, gap, ear_y + cr, thickness)
    s3d.hole(
        body, hole_d, on=s3d.grid(1, 2, 0, hole_pitch, on=s3d.Frame((hole_y, 0, thickness / 2)))
    )
    return s3d.at(body, rx=90, rz=90)


def bore_and_split(body, diameter, center, gap, tip, thickness):
    s3d.hole(body, diameter, on=s3d.Frame((center, 0, thickness / 2)))
    tool = s3d.extrude("split", s3d.rect(tip - center + gap, gap), thickness * 2, both=True)
    s3d.at(tool, x=(tip + center) / 2)
    return s3d.cut(body, tool)
