import math

import sand3d as s3d


def illuminator_cradle_alone():
    b0 = illuminator_cradle_body()
    return s3d.assembly("illuminator_cradle_alone", b0)


def illuminator_cradle_body():
    return s3d.group(
        "illuminator_cradle_body",
        s3d.transform(
            illuminator_cradle("illuminator_cradle"), x=0, y=0, z=14.55, rx=0, ry=0, rz=0
        ),
    )


def illuminator_cradle(name, w=38.35, d=25.4, h=29.11, bore=28.57, bevel=5):
    body = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    s3d.hole(body, bore, on=s3d.local(body, z=h / 2, rx=90))
    body = s3d.chamfer(body, bevel, edges="top")
    return body
