import math

import sand3d as s3d


def latch_hook_alone():
    b0 = latch_hook_body()
    return s3d.assembly("latch_hook_alone", b0)


def latch_hook_body():
    return s3d.group(
        "latch_hook_body",
        s3d.transform(latch_hook("latch_hook"), x=0, y=0, z=3.17, rx=0, ry=0, rz=0),
    )


def latch_hook(name, w=65.4, d=25.4, t=6.35):
    half = w / 2
    r = t
    neck = d / 2
    outline = s3d.poly(
        [
            (-neck, -d / 2),
            (-neck, 0),
            (-r, 0),
            (-r, -d / 4),
            (r, -d / 4),
            (r, 0),
            (neck, 0),
            (neck, -d / 2),
            (half - r, -d / 2),
            s3d.arc(center=(half - r, -d / 2 + r), r=r, start=270, end=430),
            (neck, d / 2),
            (-neck, d / 2),
            s3d.arc(center=(-(half - r), -d / 2 + r), r=r, start=110, end=270),
        ]
    )
    return s3d.extrude(name, outline, t, both=True)
