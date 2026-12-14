import math

import sand3d as s3d


def angular_nameplate_letter_alone():
    b0 = angular_nameplate_letter_body()
    return s3d.assembly("angular_nameplate_letter_alone", b0)


def angular_nameplate_letter_body():
    return s3d.group(
        "angular_nameplate_letter_body",
        s3d.transform(
            angular_nameplate_letter("angular_nameplate_letter"), x=0, y=0, z=2.54, rx=0, ry=0, rz=0
        ),
    )


def angular_nameplate_letter(
    name,
    width=8.584,
    length=22.85,
    thickness=5.08,
    stem=2.54,
    upper_stem=2.62,
    shoulder_y=5.07,
    upper_root_y=2.90,
    upper_inner_x=0.48,
    upper_tip_x=3.65,
    junction_x=-0.75,
    junction_y=-1.34,
    lower_root_y=-5.15,
    lower_tip_x=1.66,
):
    left = -width / 2
    bottom = -length / 2
    outline = s3d.poly(
        [
            (left, bottom),
            (left, length / 2),
            (left + upper_stem, length / 2),
            (left + upper_stem, upper_root_y),
            (upper_inner_x, shoulder_y),
            (upper_tip_x, shoulder_y),
            (junction_x, junction_y),
            (width / 2, bottom),
            (lower_tip_x, bottom),
            (left + stem, lower_root_y),
            (left + stem, bottom),
        ]
    )
    return s3d.extrude(name, outline, thickness, both=True)
