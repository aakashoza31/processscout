import math

import sand3d as s3d


def i_beam_alone():
    b0 = i_beam_body()
    return s3d.assembly("i_beam_alone", b0)


def i_beam_body():
    return s3d.group(
        "i_beam_body",
        s3d.transform(i_beam("i_beam"), x=0, y=0, z=2063.75, rx=0, ry=0, rz=0),
    )


def i_beam(name, w=174.77, d=203.2, length=4127.5):
    flange = 9.53
    web = 9.53
    profile = s3d.poly(
        [
            (-w / 2, -d / 2),
            (w / 2, -d / 2),
            (w / 2, -d / 2 + flange),
            (web / 2, -d / 2 + flange),
            (web / 2, d / 2 - flange),
            (w / 2, d / 2 - flange),
            (w / 2, d / 2),
            (-w / 2, d / 2),
            (-w / 2, d / 2 - flange),
            (-web / 2, d / 2 - flange),
            (-web / 2, -d / 2 + flange),
            (-w / 2, -d / 2 + flange),
        ]
    )
    return s3d.extrude(name, profile, length, both=True)
