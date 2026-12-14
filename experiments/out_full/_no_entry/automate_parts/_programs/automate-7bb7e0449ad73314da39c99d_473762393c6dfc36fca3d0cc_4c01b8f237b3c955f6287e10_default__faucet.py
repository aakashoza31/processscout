import math

import sand3d as s3d


def faucet_alone():
    b0 = faucet_body()
    return s3d.assembly("faucet_alone", b0)


def faucet_body():
    return s3d.group(
        "faucet_body",
        s3d.transform(faucet("faucet"), x=0, y=0, z=55.28, rx=0, ry=0, rz=0),
    )


def faucet(name, shaft_d=12.7, shaft_len=76.2, bend_d=50.8):
    radius = bend_d / 2
    bottom = -(shaft_len + radius + shaft_d / 2) / 2
    shoulder = bottom + shaft_len
    stem = s3d.at(s3d.cylinder(name, shaft_d, shaft_len), x=radius, z=bottom)
    bend = round_bend(shaft_d, radius, shoulder)
    return s3d.join(stem, bend)


def round_bend(diameter, radius, height):
    path = s3d.arc(r=radius, start=0, end=180)
    bend = s3d.wire("bend", path, diameter)
    return s3d.at(bend, rx=90, z=height)
