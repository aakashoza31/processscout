import math

import sand3d as s3d


def masonry_chamber_shell_alone():
    b0 = masonry_chamber_shell_body()
    return s3d.assembly("masonry_chamber_shell_alone", b0)


def masonry_chamber_shell_body():
    return s3d.group(
        "masonry_chamber_shell_body",
        s3d.transform(
            masonry_chamber_shell("masonry_chamber_shell"), x=0, y=0, z=1125, rx=0, ry=0, rz=0
        ),
    )


def masonry_chamber_shell(
    name,
    width=1500,
    depth=1500,
    height=2250,
    wall_x=100.5,
    wall_y=100,
    collar_height=250,
    return_x=431.5,
    return_y=427.5,
    jog=49.78,
):
    left, right = -width / 2, width / 2
    front, back = -depth / 2, depth / 2
    inner_x = right - wall_x
    inner_y = back - wall_y
    shoulder_x = left + return_x
    outline = s3d.poly(
        [
            (left, inner_y - jog),
            (shoulder_x, inner_y - jog),
            (shoulder_x, inner_y),
            (inner_x, inner_y),
            (inner_x, front),
            (right, front),
            (right, back),
            (left, back),
        ]
    )
    body = s3d.at(s3d.extrude(name, outline, height - collar_height), z=-height / 2)
    collar = make_collar(
        width, depth, collar_height, shoulder_x, inner_x, front + return_y, inner_y
    )
    collar = s3d.at(collar, z=height / 2 - collar_height)
    return s3d.join(body, collar)


def make_collar(width, depth, thickness, left, right, front, back):
    collar = s3d.extrude("collar", s3d.rect(width, depth), thickness)
    return s3d.pocket(
        collar,
        s3d.rect(right - left, back - front),
        depth=thickness,
        on=collar.face("top").move(x=(left + right) / 2, y=(front + back) / 2),
    )
