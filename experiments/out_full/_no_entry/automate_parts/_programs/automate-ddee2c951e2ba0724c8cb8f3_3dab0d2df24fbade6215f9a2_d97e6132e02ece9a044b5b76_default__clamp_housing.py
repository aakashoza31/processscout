import math

import sand3d as s3d


def clamp_housing_alone():
    b0 = clamp_housing_body()
    return s3d.assembly("clamp_housing_alone", b0)


def clamp_housing_body():
    return s3d.group(
        "clamp_housing_body",
        s3d.transform(clamp_housing("clamp_housing"), x=0, y=0, z=38.11, rx=0, ry=0, rz=0),
    )


def clamp_housing(
    name,
    w=127,
    h=76.2,
    corner=12.7,
    bore=38.1,
    bore_z=-6.36,
    saddle_l=27.94,
    handle_d=12.06,
    handle_l=48.26,
    screw_d=6.99,
    screw_r=25.4,
    rim=5.08,
):
    body = s3d.extrude(name, s3d.rect(w, w), h, taper=math.degrees(math.atan(1 / 3)))
    body = s3d.at(body, z=-h / 2)
    body = s3d.soften(body, corner)
    body = saddle(body, bore, saddle_l, h / 2, rim)
    body = cross_bores(body, bore, bore_z, w)
    body = s3d.hole(
        body,
        screw_d,
        depth=corner + 0.5,
        on=s3d.ring(4, screw_r, on=s3d.Frame(origin=(0, 0, -h / 2), normal=(0, 0, -1))),
    )
    bar = s3d.extrude("handle", s3d.circle(handle_d), handle_l, both=True)
    bar = s3d.at(bar, ry=90, z=h / 2 - handle_d / 2)
    return s3d.join(body, bar)


def saddle(body, diameter, length, height, radius):
    body = s3d.hole(
        body, diameter, depth=length, on=s3d.Frame(origin=(length / 2, 0, height), normal=(1, 0, 0))
    )
    return s3d.soften(body, radius)


def cross_bores(body, diameter, height, width):
    body = s3d.hole(body, diameter, on=s3d.Frame(origin=(width / 2, 0, height), normal=(1, 0, 0)))
    return s3d.hole(body, diameter, on=s3d.Frame(origin=(0, width / 2, height), normal=(0, 1, 0)))
