import math

import sand3d as s3d


def shaft_clamp_alone():
    b0 = shaft_clamp_body()
    return s3d.assembly("shaft_clamp_alone", b0)


def shaft_clamp_body():
    return s3d.group(
        "shaft_clamp_body",
        s3d.transform(shaft_clamp("shaft_clamp"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def shaft_clamp(name, w=26, d=12, h=10, hole_d=3.5, bore_d=7.99):
    inset = w * 0.17
    side_height = d * 0.42
    body = s3d.extrude(
        name,
        s3d.poly(
            [
                (-w / 2, -d / 2),
                (w / 2, -d / 2),
                (w / 2, -d / 2 + side_height),
                (w / 2 - inset, d / 2),
                (-w / 2 + inset, d / 2),
                (-w / 2, -d / 2 + side_height),
            ]
        ),
        h,
        both=True,
    )
    s3d.hole(body, hole_d, on=s3d.grid(2, 1, 11).move(y=-2.5))
    s3d.hole(body, bore_d, on=(0, 4.49))
    return body
