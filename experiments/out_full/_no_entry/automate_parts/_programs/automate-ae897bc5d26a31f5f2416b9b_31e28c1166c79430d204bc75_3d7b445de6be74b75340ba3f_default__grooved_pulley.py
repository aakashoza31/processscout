import math

import sand3d as s3d


def grooved_pulley_alone():
    b0 = grooved_pulley_body()
    return s3d.assembly("grooved_pulley_alone", b0)


def grooved_pulley_body():
    return s3d.group(
        "grooved_pulley_body",
        s3d.transform(grooved_pulley("grooved_pulley"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def grooved_pulley(name, length=10, outer_d=20, bore_d=3, groove_d=14, cone_pitch=4.5, offset=0.15):
    radius = outer_d / 2
    groove_radius = groove_d / 2
    half_len = length / 2
    valley_half = (length - 2 * cone_pitch) / 2
    rim = 2 * valley_half
    profile = [
        (0, -half_len),
        (radius, -half_len),
        (radius, -half_len + rim),
        (groove_radius, -valley_half),
        (groove_radius, valley_half),
        (radius, half_len - rim),
        (radius, half_len),
        (0, half_len),
    ]
    pulley = s3d.at(s3d.revolve(name, profile), ry=90)
    return axle_bore(pulley, bore_d, offset)


def axle_bore(pulley, diameter, offset):
    return s3d.hole(pulley, diameter, on=s3d.Frame(origin=(0, 0, -offset), normal=(1, 0, 0)))
