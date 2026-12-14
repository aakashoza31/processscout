import math

import sand3d as s3d


def slide_platform_alone():
    b0 = slide_platform_body()
    return s3d.assembly("slide_platform_alone", b0)


def slide_platform_body():
    return s3d.group(
        "slide_platform_body",
        s3d.transform(slide_platform("slide_platform"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0),
    )


def slide_platform(name, w=40, d=22, t=5):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(plate, 1.78, on=[(-16, -8), (-16, -3)])
    s3d.hole(plate, 6.76, depth=2.46, on=s3d.Frame((0, 0, 1.19), normal=(0, 0, -1)))
    s3d.hole(plate, 11.11, depth=2.54, on=s3d.Frame((0, 0, 2.5), normal=(0, 0, -1)))
    s3d.hole(
        plate,
        6.3,
        depth=w,
        on=[
            s3d.Frame((-w / 2, -8, -3), normal=(-1, 0, 0)),
            s3d.Frame((-w / 2, 8, -3), normal=(-1, 0, 0)),
        ],
    )
    return plate
