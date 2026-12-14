import math

import sand3d as s3d


def base_rail_alone():
    b0 = base_rail_body()
    return s3d.assembly("base_rail_alone", b0)


def base_rail_body():
    return s3d.group(
        "base_rail_body",
        s3d.transform(base_rail("base_rail"), x=0, y=0, z=2.05, rx=0, ry=0, rz=0),
    )


def base_rail(name, w=3.6, length=13, h=3.3, shaft_d=0.8, shaft_l=0.68, shaft_pitch=10):
    body = s3d.extrude(name, s3d.rect(w, length), h, both=True)
    body = s3d.at(body, z=shaft_l / 2)
    shafts = s3d.at(
        s3d.cylinder("shaft", shaft_d, shaft_l),
        on=s3d.grid(1, 2, 0, shaft_pitch),
        z=-h / 2 - shaft_l / 2,
    )
    s3d.join(body, shafts)
    return body
