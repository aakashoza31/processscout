import math

import sand3d as s3d


def nose_fairing_alone():
    b0 = nose_fairing_body()
    return s3d.assembly("nose_fairing_alone", b0)


def nose_fairing_body():
    return s3d.group(
        "nose_fairing_body",
        s3d.transform(nose_fairing("nose_fairing"), x=0, y=0, z=4, rx=0, ry=0, rz=0),
    )


def nose_fairing(name, w=40, length=60, thickness=8):
    narrow = w * 0.2
    profile = s3d.poly(
        [
            (-narrow / 2, -length / 2),
            (narrow / 2, -length / 2),
            (w / 2, length / 2),
            (-w / 2, length / 2),
        ]
    )
    return s3d.extrude(name, profile, thickness, both=True)
