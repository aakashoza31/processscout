import math

import sand3d as s3d


def gasket_alone():
    b0 = gasket_body()
    return s3d.assembly("gasket_alone", b0)


def gasket_body():
    return s3d.group(
        "gasket_body",
        s3d.transform(gasket("gasket"), x=0, y=0, z=0.1, rx=0, ry=0, rz=0),
    )


def gasket(name, w=9.6, length=29.6, t=0.2, bore_d=6.6, bore_y=2.5):
    plate = s3d.extrude(name, s3d.rect(w, length), t, both=True)
    s3d.hole(plate, bore_d, on=(0, bore_y))
    return plate
