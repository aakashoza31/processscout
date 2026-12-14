import math

import sand3d as s3d


def forked_nameplate_letter_alone():
    b0 = forked_nameplate_letter_body()
    return s3d.assembly("forked_nameplate_letter_alone", b0)


def forked_nameplate_letter_body():
    return s3d.group(
        "forked_nameplate_letter_body",
        s3d.transform(
            forked_nameplate_letter("forked_nameplate_letter"), x=0, y=0, z=2.54, rx=0, ry=0, rz=0
        ),
    )


def forked_nameplate_letter(
    name,
    width=17.04,
    height=26.99,
    thickness=5.08,
    rail=2.54,
    left_shoulder=5.75,
    right_shoulder=4.55,
    notch_x=0.65,
    notch_y=-0.05,
    web_y=-3.33,
    web_left=-0.72,
    web_right=2.52,
    inner_top=8.42,
):
    half = width / 2
    top = height / 2
    inner = half - rail
    outline = s3d.poly(
        [
            (-half, -top),
            (-half, top),
            (-left_shoulder, top),
            (notch_x, notch_y),
            (right_shoulder, top),
            (half, top),
            (half, -top),
            (inner, -top),
            (inner, inner_top),
            (web_right, web_y),
            (web_left, web_y),
            (-inner, inner_top),
            (-inner, -top),
        ]
    )
    return s3d.extrude(name, outline, thickness, both=True)
