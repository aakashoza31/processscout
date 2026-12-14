import math

import sand3d as s3d


def center_right_spacer_alone():
    b0 = center_right_spacer_body()
    return s3d.assembly("center_right_spacer_alone", b0)


def center_right_spacer_body():
    return s3d.group(
        "center_right_spacer_body",
        s3d.transform(
            center_right_spacer("center_right_spacer"), x=0, y=0, z=6.35, rx=0, ry=0, rz=0
        ),
    )


def center_right_spacer(
    name, width=101.6, length=203.2, thickness=12.7, opening_length=44.45, ramp_angle=22.5
):
    plate = s3d.extrude(name, s3d.rect(width, length), thickness, both=True)
    return slanted_opening(plate, width - 2 * thickness, opening_length, thickness, ramp_angle)


def slanted_opening(plate, width, length, thickness, angle):
    rise = thickness
    shift = rise / math.tan(math.radians(angle))
    profile = s3d.poly(
        [
            (-length / 2 + shift, -rise),
            (length / 2 + shift, -rise),
            (length / 2 - shift, rise),
            (-length / 2 - shift, rise),
        ]
    )
    tool = s3d.extrude("slanted_opening", profile, width, both=True)
    tool = s3d.at(tool, on=s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1)))
    return s3d.cut(plate, tool)
