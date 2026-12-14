import math

import sand3d as s3d


def blade_yoke_alone():
    b0 = blade_yoke_body()
    return s3d.assembly("blade_yoke_alone", b0)


def blade_yoke_body():
    return s3d.group(
        "blade_yoke_body",
        s3d.transform(blade_yoke("blade_yoke"), x=0, y=0, z=4, rx=0, ry=0, rz=0),
    )


def blade_yoke(name, w=19.9, d=26.95, t=8, pin_d=5.4, pin_pitch=15.5, inner_d=13.5):
    cy = (w - d) / 2
    top = d / 2
    step = top - t
    tip = pin_pitch - w / 2
    outline = s3d.poly(
        [
            (w / 2, cy),
            (w / 2, top),
            (tip, top),
            (tip, step),
            (inner_d / 2, step),
            (inner_d / 2, cy),
            s3d.arc(center=(0, cy), r=inner_d / 2, start=0, end=-180),
            (-inner_d / 2, step),
            (-tip, step),
            (-tip, top),
            (-w / 2, top),
            (-w / 2, cy),
            s3d.arc(center=(0, cy), r=w / 2, start=180, end=360),
        ]
    )
    body = s3d.extrude(name, outline, t, both=True)
    return pin_bore(body, w, top - t / 2, pin_d)


def pin_bore(body, width, y, diameter):
    side = s3d.Frame((width / 2, y, 0), normal=(1, 0, 0))
    return s3d.hole(body, diameter, on=side, depth=width)
