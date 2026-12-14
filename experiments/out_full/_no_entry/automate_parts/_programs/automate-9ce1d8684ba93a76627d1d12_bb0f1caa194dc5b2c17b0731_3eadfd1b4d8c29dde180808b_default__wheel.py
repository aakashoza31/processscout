import math

import sand3d as s3d


def wheel_alone():
    b0 = wheel_body()
    return s3d.assembly("wheel_alone", b0)


def wheel_body():
    return s3d.group(
        "wheel_body",
        s3d.transform(wheel("wheel"), x=0, y=0, z=8.66, rx=0, ry=0, rz=0),
    )


def wheel(name, ring_d=12, rim_r=2, web_t=2.86, bore_d=3):
    half = web_t / 2
    radius = ring_d / 2
    angle = math.degrees(math.asin(half / rim_r))
    inner = radius - math.sqrt(rim_r**2 - half**2)
    profile = s3d.poly(
        [
            (0, -half),
            (inner, -half),
            s3d.arc(center=(radius, 0), r=rim_r, start=180 + angle, end=360 + 180 - angle),
            (0, half),
        ]
    )
    ob = s3d.revolve(name, profile)
    ob = axle_bore(ob, bore_d)
    return s3d.at(ob, rx=90)


def axle_bore(ob, diameter):
    return s3d.hole(ob, diameter)
