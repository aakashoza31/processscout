import math

import sand3d as s3d


def guide_carriage_alone():
    b0 = guide_carriage_body()
    return s3d.assembly("guide_carriage_alone", b0)


def guide_carriage_body():
    return s3d.group(
        "guide_carriage_body",
        s3d.transform(guide_carriage("guide_carriage"), x=0, y=0, z=17.5, rx=0, ry=0, rz=0),
    )


def guide_carriage(
    name,
    width=20,
    length=60,
    height=35,
    bore_d=25,
    shoulder=12.86,
    shoulder_r=10,
    blend_r=5,
    upper_r=7,
    upper_z=5.5,
    drill_d=6.5,
    drill_angle=15,
    drill_depth=21.09,
    drill_x=0.96,
    drill_y=21.44,
    drill_z=-2.98,
):
    outline = carriage_outline(length, height, shoulder, shoulder_r, blend_r, upper_r, upper_z)
    body = s3d.extrude(name, outline, width, both=True)
    body = s3d.transform(body, rx=90, rz=90)
    s3d.hole(body, bore_d, on=s3d.Frame(normal=(1, 0, 0)))
    inclined_drills(body, drill_d, drill_angle, drill_depth, drill_x, drill_y, drill_z)
    return body


def carriage_outline(length, height, shoulder, shoulder_r, blend_r, upper_r, upper_z):
    zc = height / 2 - shoulder_r
    outer = length / 2
    top_center = (24.12, 17.45)
    bottom_center = (24.07, -height / 2)
    half = s3d.poly(
        [
            (0, height / 2),
            (shoulder, height / 2),
            s3d.arc(center=(shoulder, zc), r=shoulder_r, start=90, end=40),
            s3d.arc(center=top_center, r=blend_r, start=220, end=265),
            s3d.arc(center=(outer - upper_r, upper_z), r=upper_r, start=85, end=0),
            (outer, -zc),
            s3d.arc(center=(outer - blend_r, -zc), r=blend_r, start=0, end=-85),
            s3d.arc(center=bottom_center, r=blend_r, start=85, end=140),
            s3d.arc(center=(shoulder, -zc), r=shoulder_r, start=-40, end=-90),
            (0, -height / 2),
        ]
    )
    return s3d.mirror(half)


def inclined_drills(body, diameter, angle, depth, x, y, z):
    theta = math.radians(angle)
    dy = math.sin(theta)
    dz = -math.cos(theta)
    frame = s3d.Frame((x, y + depth / 2 * dy, z + depth / 2 * dz), normal=(0, dy, dz))
    frame_other = s3d.Frame((x, -y - depth / 2 * dy, z + depth / 2 * dz), normal=(0, -dy, dz))
    s3d.hole(body, diameter, depth=depth, on=[frame, frame_other])
