import math

import sand3d as s3d


def sliding_jaw_alone():
    b0 = sliding_jaw_body()
    return s3d.assembly("sliding_jaw_alone", b0)


def sliding_jaw_body():
    return s3d.group(
        "sliding_jaw_body",
        s3d.transform(sliding_jaw("sliding_jaw"), x=0, y=0, z=6, rx=0, ry=0, rz=0),
    )


def sliding_jaw(
    name,
    length=75,
    width=12,
    height=12,
    bore_d=6,
    bore_pitch=30,
    ramp_run=30,
    tip_height=2.5,
    bore_end=8,
):
    half_l = length / 2
    half_h = height / 2
    profile = s3d.poly(
        [
            (-half_l, -half_h),
            (half_l, -half_h),
            (half_l, -half_h + tip_height),
            (half_l - ramp_run, half_h),
            (-half_l, half_h),
        ]
    )
    jaw = s3d.at(s3d.extrude(name, profile, width, both=True), rx=90)
    return jaw_bores(jaw, bore_d, bore_pitch, -half_l + bore_end + bore_pitch / 2)


def jaw_bores(jaw, diameter, pitch, center):
    return s3d.hole(jaw, diameter, on=s3d.grid(2, 1, pitch).move(x=center))
