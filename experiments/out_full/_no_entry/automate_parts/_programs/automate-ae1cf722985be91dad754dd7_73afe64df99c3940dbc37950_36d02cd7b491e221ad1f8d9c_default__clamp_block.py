import math

import sand3d as s3d


def clamp_block_alone():
    b0 = clamp_block_body()
    return s3d.assembly("clamp_block_alone", b0)


def clamp_block_body():
    return s3d.group(
        "clamp_block_body",
        s3d.transform(clamp_block("clamp_block"), x=0, y=0, z=52.5, rx=0, ry=0, rz=0),
    )


def clamp_block(
    name,
    w=102.16,
    length=414.11,
    h=105,
    bore_d=110.82,
    flange=25,
    pilot_d=8.1,
    opening_low=-106.15,
    opening_high=97.89,
):
    body = s3d.extrude(name, s3d.rect(w, length), h, both=True)
    body = window(body, w, opening_low, opening_high, h - 2 * flange)
    body = saddle_bore(body, bore_d, flange, h)
    body = pilot_hole(body, pilot_d, flange)
    return body


def window(body, w, low, high, height):
    tool = s3d.extrude("window", s3d.rect(w, high - low), height, both=True)
    return s3d.cut(body, s3d.at(tool, y=(high + low) / 2))


def saddle_bore(body, diameter, depth, height):
    return s3d.hole(
        body, diameter, depth=depth, on=s3d.Frame((0, 0, -height / 2), normal=(0, 0, -1))
    )


def pilot_hole(body, diameter, depth):
    return s3d.hole(body, diameter, depth=depth, on=body.face("top"))
