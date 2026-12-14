import math

import sand3d as s3d


def corner_post_alone():
    b0 = corner_post_body()
    return s3d.assembly("corner_post_alone", b0)


def corner_post_body():
    return s3d.group(
        "corner_post_body",
        s3d.transform(corner_post("corner_post"), x=0, y=0, z=229, rx=0, ry=0, rz=0),
    )


def corner_post(name, w=20, d=20, h=458):
    t = w / 10
    outline = s3d.poly(
        [
            (-w / 2, d / 2 - t),
            (w / 2 - t, d / 2 - t),
            (w / 2 - t, -d / 2),
            (w / 2, -d / 2),
            (w / 2, d / 2),
            (-w / 2, d / 2),
        ]
    )
    return s3d.extrude(name, outline, h, both=True)
