import math

import sand3d as s3d


def curved_front_apron_alone():
    b0 = curved_front_apron_body()
    return s3d.assembly("curved_front_apron_alone", b0)


def curved_front_apron_body():
    return s3d.group(
        "curved_front_apron_body",
        s3d.transform(curved_front_apron("curved_front_apron"), x=0, y=0, z=160, rx=0, ry=0, rz=0),
    )


def curved_front_apron(name, width=1500, thickness=20, height=320):
    half = width / 2
    top = height / 2
    bottom = -top
    outline = s3d.poly(
        [
            (-half, bottom),
            (-half, top),
            (half, top),
            (half, bottom),
            (half * 0.96, bottom),
            (half * 0.93, bottom * 0.10),
            (half * 0.88, bottom * 0.14),
            (half * 0.78, bottom * 0.20),
            (half * 0.62, bottom * 0.30),
            (half * 0.40, bottom * 0.43),
            (half * 0.20, bottom * 0.52),
            (0, bottom * 0.40),
            (-half * 0.20, bottom * 0.52),
            (-half * 0.40, bottom * 0.43),
            (-half * 0.62, bottom * 0.30),
            (-half * 0.78, bottom * 0.20),
            (-half * 0.88, bottom * 0.14),
            (-half * 0.93, bottom * 0.10),
            (-half * 0.96, bottom),
        ]
    )
    apron = s3d.extrude(name, outline, thickness, both=True)
    return s3d.at(apron, rx=90)
