import math

import sand3d as s3d


def sliding_cover_alone():
    b0 = sliding_cover_body()
    return s3d.assembly("sliding_cover_alone", b0)


def sliding_cover_body():
    return s3d.group(
        "sliding_cover_body",
        s3d.transform(sliding_cover("sliding_cover"), x=0, y=0, z=1, rx=0, ry=0, rz=0),
    )


def sliding_cover(name, w=85, d=60, t=2):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(plate, 3.2, on=s3d.grid(2, 2, w - 10, d - 10))
    s3d.hole(plate, 10, on=(12, -5))
    return plate
