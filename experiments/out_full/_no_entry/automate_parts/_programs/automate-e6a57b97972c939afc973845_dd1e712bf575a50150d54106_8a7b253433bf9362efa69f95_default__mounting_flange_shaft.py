import math

import sand3d as s3d


def mounting_flange_shaft_alone():
    b0 = mounting_flange_shaft_body()
    return s3d.assembly("mounting_flange_shaft_alone", b0)


def mounting_flange_shaft_body():
    return s3d.group(
        "mounting_flange_shaft_body",
        s3d.transform(
            mounting_flange_shaft("mounting_flange_shaft"), x=0, y=0, z=30, rx=0, ry=0, rz=0
        ),
    )


def mounting_flange_shaft(
    name,
    flange_d=60,
    flange_t=10,
    shaft_d=22,
    shaft_l=59,
    bore_d=10,
    hole_d=5,
    bolt_pitch=40,
    groove_r=30,
    groove_ring_d=80.09,
    groove_pitch=18,
    chamfer=1,
):
    front = -shaft_l / 2 + 0.14
    end = front + shaft_l
    radius = shaft_d / 2
    major = groove_ring_d / 2
    half_width = math.sqrt(groove_r**2 - (major - radius) ** 2)
    angle = math.degrees(math.acos((major - radius) / groove_r))
    center = end - flange_t - groove_pitch
    outline = [
        (0, front),
        (radius + chamfer, front),
        (radius, front + chamfer),
        (radius, center - half_width),
        s3d.arc(center=(major, center), r=groove_r, start=180 + angle, end=180 - angle),
        (radius, center + groove_pitch - half_width),
        s3d.arc(
            center=(major, center + groove_pitch), r=groove_r, start=180 + angle, end=180 - angle
        ),
        (radius, end - chamfer),
        (radius - chamfer, end),
        (0, end),
    ]
    shaft = s3d.at(s3d.revolve(name, s3d.poly(outline)), ry=90)
    flange = s3d.at(
        s3d.extrude("flange", s3d.circle(flange_d), flange_t, both=True),
        ry=90,
        x=front - flange_t / 2,
    )
    part = s3d.join(shaft, flange)
    flange_holes(part, front, bolt_pitch, hole_d, hole_d + chamfer)
    blind_bore(part, end, bore_d, flange_t * 2)
    return part


def flange_holes(part, front, pitch, small_d, large_d):
    frame = s3d.Frame((front, 0, 0), normal=(1, 0, 0))
    s3d.hole(part, small_d, on=s3d.grid(2, 1, pitch, on=frame))
    s3d.hole(part, large_d, on=s3d.grid(1, 2, 0, pitch, on=frame))


def blind_bore(part, end, diameter, depth):
    s3d.hole(part, diameter, depth=depth, on=s3d.Frame((end, 0, 0), normal=(1, 0, 0)))
    point_length = diameter / 2 / math.tan(math.radians(118 / 2))
    point = s3d.at(s3d.cone("drill_point", diameter, point_length), ry=-90, x=end - depth)
    s3d.cut(part, point)
