import math

import sand3d as s3d


def part_f_alone():
    b0 = part_f_body()
    return s3d.assembly("part_f_alone", b0)


def part_f_body():
    return s3d.group(
        "part_f_body",
        s3d.transform(part_f("part_f"), x=0, y=0, z=15.79, rx=0, ry=0, rz=0),
    )


def part_f(
    name, thickness=4.9, width=10.38, height=30.49, bore_d=4, bore_y=2.25, bore_z=-10.09, rim=0.4
):
    outline = lever_outline(width, height)
    body = s3d.at(s3d.extrude(name, outline, thickness, both=True), ry=90)
    s3d.hole(body, bore_d, on=s3d.Frame((thickness / 2, bore_y, bore_z), normal=(1, 0, 0)))
    return body


def lever_outline(width, height):
    return s3d.spline(
        [
            (-height * 0.5, -width * 0.25),
            (-height * 0.43, -width * 0.36),
            (-height * 0.27, -width * 0.39),
            (0, -width * 0.38),
            (height * 0.18, -width * 0.40),
            (height * 0.36, -width * 0.5),
            (height * 0.44, -width * 0.44),
            (height * 0.5, -width * 0.15),
            (height * 0.48, width * 0.13),
            (height * 0.42, width * 0.38),
            (height * 0.35, width * 0.5),
            (height * 0.23, width * 0.45),
            (-height * 0.30, 0),
            (-height * 0.46, -width * 0.16),
        ],
        closed=True,
    )
