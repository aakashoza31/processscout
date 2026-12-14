import math

import sand3d as s3d


def three_arm_corner_fitting_alone():
    b0 = three_arm_corner_fitting_body()
    return s3d.assembly("three_arm_corner_fitting_alone", b0)


def three_arm_corner_fitting_body():
    return s3d.group(
        "three_arm_corner_fitting_body",
        s3d.transform(
            three_arm_corner_fitting("three_arm_corner_fitting"),
            x=0,
            y=0,
            z=18.13,
            rx=0,
            ry=0,
            rz=0,
        ),
    )


def three_arm_corner_fitting(
    name, w=37.95, d=36.56, h=36.26, bore=8.3, flats=12.3, reach=30, tilt=20, radius=3.85
):
    half = flats / 2
    cx = w / 2 - reach - 0.055
    cy = d / 2 - half - 0.06
    cz = h / 2 - reach - 0.06
    body = make_elbow(name, half, reach, radius)
    body = s3d.at(body, x=cx, y=cy, z=cz, rx=90)
    profile = s3d.rect(flats, flats, chamfer=half / 2)
    branch = s3d.at(s3d.extrude("inclined arm", profile, reach), x=cx, y=cy, z=cz, rx=90 - tilt)
    body = s3d.join(body, branch)
    s3d.hole(body, bore, depth=reach - half, on=s3d.Frame((cx, cy, cz + reach)))
    s3d.hole(
        body, bore, depth=reach + bore / 2, on=s3d.Frame((cx + reach, cy, cz), normal=(1, 0, 0))
    )
    s3d.hole(
        body, bore, depth=reach - half, on=s3d.Frame((cx, cy, cz)).turn(rx=90 - tilt).offset(reach)
    )
    return body


def make_elbow(name, half, reach, radius):
    profile = s3d.poly(
        [
            (-half, -half / 2),
            (-half / 2, -half),
            (reach + half, -half),
            (reach + half, half),
            (half + radius, half),
            s3d.arc(center=(half + radius, half + radius), r=radius, start=270, end=180),
            (half, reach + half),
            (-half, reach + half),
        ]
    )
    ob = s3d.extrude(name, profile, 2 * half, both=True)
    s3d.chamfer(ob, half / 2, edges="top bottom")
    ob = s3d.split(ob, s3d.Frame((reach, 0, 0), normal=(-1, 0, 0)))
    return s3d.split(ob, s3d.Frame((0, reach, 0), normal=(0, -1, 0)))
