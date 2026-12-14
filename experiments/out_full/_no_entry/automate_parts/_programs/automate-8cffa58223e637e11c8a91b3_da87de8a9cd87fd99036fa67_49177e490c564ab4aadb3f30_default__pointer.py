import math

import sand3d as s3d


def pointer_alone():
    b0 = pointer_body()
    return s3d.assembly("pointer_alone", b0)


def pointer_body():
    return s3d.group(
        "pointer_body",
        s3d.transform(pointer("pointer"), x=0, y=0, z=2.79, rx=0, ry=0, rz=0),
    )


def pointer(name, diameter=19.95, length=57.54, thickness=5.59):
    radius = diameter / 2
    hub_y = -18.79
    tip_y = length / 2
    outline = s3d.poly(
        [
            s3d.arc(center=(0, hub_y), r=radius, start=135, end=405),
            (0, tip_y),
        ]
    )
    return s3d.extrude(name, outline, thickness, both=True)
