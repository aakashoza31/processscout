import math

import sand3d as s3d


def angled_support_alone():
    b0 = angled_support_body()
    return s3d.assembly("angled_support_alone", b0)


def angled_support_body():
    return s3d.group(
        "angled_support_body",
        s3d.transform(angled_support("angled_support"), x=0, y=0, z=19.05, rx=0, ry=0, rz=0),
    )


def angled_support(name, width=88.9, length=233.68, height=38.1):
    inset = height * 0.42 / 0.91
    section = s3d.poly(
        [
            (-height / 2, -length / 2 + inset),
            (height / 2, -length / 2),
            (height / 2, length / 2),
            (-height / 2, length / 2 - inset),
        ]
    )
    body = s3d.extrude(name, section, width, both=True)
    return s3d.at(body, ry=90)
