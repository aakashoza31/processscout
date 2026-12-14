import math

import sand3d as s3d


def plate_alone():
    b0 = plate_body()
    return s3d.assembly("plate_alone", b0)


def plate_body():
    return s3d.group(
        "plate_body",
        s3d.transform(plate("plate"), x=0, y=0, z=6.35, rx=0, ry=0, rz=0),
    )


def plate(name, length=304.8, width=50.8, thickness=12.7):
    ob = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    bore_small = s3d.grid(2, 1, 0, 20.64).move(x=127)
    s3d.hole(ob, 6.35, on=bore_small)
    s3d.hole(ob, 6.76, on=[(-38.1, 0), (50.8, 0)])
    s3d.hole(ob, 6.76, on=[(-82.55, 0), (95.25, 0)])
    s3d.hole(ob, 6.76, on=(-127, 0))
    s3d.hole(ob, 6.76, on=(6.35, 0))
    cone = s3d.at(s3d.cone("countersink", 14.22, 4.2, d2=6.76), z=2.1)
    ob = s3d.cut(ob, cone)
    return ob
