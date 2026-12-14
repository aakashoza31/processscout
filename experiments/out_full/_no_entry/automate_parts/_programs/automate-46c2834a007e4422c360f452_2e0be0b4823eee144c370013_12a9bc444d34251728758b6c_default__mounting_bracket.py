import math

import sand3d as s3d


def mounting_bracket_alone():
    b0 = mounting_bracket_body()
    return s3d.assembly("mounting_bracket_alone", b0)


def mounting_bracket_body():
    return s3d.group(
        "mounting_bracket_body",
        s3d.transform(mounting_bracket("mounting_bracket"), x=0, y=0, z=15, rx=0, ry=0, rz=0),
    )


def mounting_bracket(name, width=15, depth=5.68, height=30, bore_d=3.2):
    top = depth / 2 - 0.38
    bottom = -depth / 2
    profile = s3d.poly(
        [
            (-width / 2, top),
            (2.2, top),
            (2.2, 0.9),
            (width / 2, depth / 2),
            (width / 2, bottom),
            (-6.5, bottom),
            (-width / 2, -0.3),
        ]
    )
    body = s3d.extrude(name, profile, height, both=True)
    bores = [s3d.local(body, -2.5, -0.19, z, rx=90) for z in (-7.84, 7.84)]
    s3d.hole(body, bore_d, depth=5.3, on=bores)
    return body
