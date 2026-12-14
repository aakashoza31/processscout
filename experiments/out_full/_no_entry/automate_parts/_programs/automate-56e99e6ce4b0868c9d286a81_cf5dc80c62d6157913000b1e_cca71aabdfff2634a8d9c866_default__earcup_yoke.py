import math

import sand3d as s3d


def earcup_yoke_alone():
    b0 = earcup_yoke_body()
    return s3d.assembly("earcup_yoke_alone", b0)


def earcup_yoke_body():
    return s3d.group(
        "earcup_yoke_body",
        s3d.transform(earcup_yoke("earcup_yoke"), x=0, y=0, z=51.53, rx=0, ry=0, rz=0),
    )


def earcup_yoke(
    name,
    width=109.96,
    depth=39,
    height=103.07,
    outer_d=164.15,
    inner_d=159.7,
    band_width=25.4,
    ear_d=12.6,
    bore_d=6.35,
    arm_t=4.76,
    fork_length=25.5,
    fork_angle=31.3,
):
    cx = -width / 2 + 0.07
    cz = height / 2 - outer_d / 2 - 0.055
    ear_x = 40.95
    ear_z = -33.92
    start_angle = 17
    band = s3d.revolve(
        name,
        [
            (inner_d / 2, -band_width / 2),
            (outer_d / 2, -band_width / 2),
            (outer_d / 2, band_width / 2),
            (inner_d / 2, band_width / 2),
        ],
        angle=90 - start_angle,
    )
    band = s3d.at(band, rz=start_angle)
    band = s3d.transform(band, rx=90, x=cx, z=cz)
    fork = make_fork(name, ear_x, ear_z, fork_length, fork_angle, arm_t, band_width)
    inner = band_width / 2 - arm_t
    ear = make_ear(name, ear_d, depth / 2, inner)
    ear = s3d.transform(ear, rx=-90, x=ear_x, z=ear_z)
    other = s3d.transform(s3d.copy(ear), mirror="y")
    result = s3d.join(band, fork, ear, other)
    result = s3d.hole(result, bore_d, on=s3d.Frame((ear_x, inner, ear_z), (0, -1, 0)), depth=arm_t)
    result = s3d.hole(result, bore_d, on=s3d.Frame((ear_x, -inner, ear_z), (0, 1, 0)), depth=arm_t)
    return result


def make_fork(name, x, z, length, angle, t, w):
    profile_depth = 8.1
    arm = s3d.extrude(name + "_arm", s3d.rect(profile_depth, t, r=0.635), length)
    arm = s3d.at(arm, ry=-angle, x=x, y=(w - t) / 2, z=z)
    twin = s3d.transform(s3d.copy(arm), mirror="y")
    bridge = s3d.extrude(name + "_bridge", s3d.rect(profile_depth, w), profile_depth)
    bridge = s3d.at(
        bridge,
        ry=-angle,
        x=x - length * math.sin(math.radians(angle)),
        z=z + length * math.cos(math.radians(angle)),
    )
    return s3d.join(arm, twin, bridge)


def make_ear(name, d, outer, inner):
    length = outer - inner
    ear = s3d.cone(name + "_ear", d - 1.4, length, d2=d)
    return s3d.at(ear, z=inner)
