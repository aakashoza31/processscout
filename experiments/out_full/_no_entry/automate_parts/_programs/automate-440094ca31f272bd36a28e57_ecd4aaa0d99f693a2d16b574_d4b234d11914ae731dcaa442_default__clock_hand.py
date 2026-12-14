import math

import sand3d as s3d


def clock_hand_alone():
    b0 = clock_hand_body()
    return s3d.assembly("clock_hand_alone", b0)


def clock_hand_body():
    return s3d.group(
        "clock_hand_body",
        s3d.transform(clock_hand("clock_hand"), x=0, y=0, z=1.5, rx=0, ry=0, rz=0),
    )


def clock_hand(name, d=18.31, length=41.02, t=3):
    r = d / 2
    center_y = -11.35
    tip_y = length / 2
    outline = s3d.poly(
        [
            s3d.arc(center=(0, center_y), r=r, start=110, end=430),
            (0, tip_y),
        ]
    )
    return s3d.extrude(name, outline, t, both=True)
