import math

import sand3d as s3d


def grooved_pulley_alone():
    b0 = grooved_pulley_body()
    return s3d.assembly("grooved_pulley_alone", b0)


def grooved_pulley_body():
    return s3d.group(
        "grooved_pulley_body",
        s3d.transform(grooved_pulley("grooved_pulley"), x=0, y=0, z=4.38, rx=0, ry=0, rz=0),
    )


def grooved_pulley(
    name, diameter=20, height=8.75, bore_d=5.5, shaft_length=2.88, pitch=5.88, groove_depth=2.2
):
    radius = diameter / 2
    half_height = height / 2
    groove_half = (height - pitch) / 2
    profile = [
        (0, -half_height),
        (radius, -half_height),
        (radius, -groove_half),
        (radius - groove_depth, 0),
        (radius, groove_half),
        (radius, half_height),
        (0, half_height),
    ]
    pulley = s3d.revolve(name, profile)
    s3d.hole(pulley, bore_d)
    return pulley
