import math

import sand3d as s3d


def center_left_spacer_alone():
    b0 = center_left_spacer_body()
    return s3d.assembly("center_left_spacer_alone", b0)


def center_left_spacer_body():
    return s3d.group(
        "center_left_spacer_body",
        s3d.transform(center_left_spacer("center_left_spacer"), x=0, y=0, z=6.35, rx=0, ry=0, rz=0),
    )


def center_left_spacer(
    name,
    width=101.6,
    length=203.2,
    thickness=12.7,
    opening_length=44.45,
    opening_center=-62.23,
    incline=22.5,
):
    plate = s3d.extrude(name, s3d.rect(width, length), thickness, both=True)
    return inclined_opening(
        plate, width - 2 * thickness, opening_length, thickness, opening_center, incline
    )


def inclined_opening(plate, width, length, thickness, center, angle):
    shift = thickness / (2 * math.tan(math.radians(angle)))
    low = center - length / 2
    high = center + length / 2
    profile = s3d.poly(
        [
            (low + shift, -thickness / 2),
            (high + shift, -thickness / 2),
            (high - shift, thickness / 2),
            (low - shift, thickness / 2),
        ]
    )
    tool = s3d.extrude(
        "inclined_opening", profile, width, both=True, on=s3d.Frame(normal=(1, 0, 0))
    )
    return s3d.cut(plate, tool)
