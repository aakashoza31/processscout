import math

import sand3d as s3d


def lower_clamp_arm_alone():
    b0 = lower_clamp_arm_body()
    return s3d.assembly("lower_clamp_arm_alone", b0)


def lower_clamp_arm_body():
    return s3d.group(
        "lower_clamp_arm_body",
        s3d.transform(lower_clamp_arm("lower_clamp_arm"), x=0, y=0, z=6, rx=0, ry=0, rz=0),
    )


def lower_clamp_arm(
    name,
    length=75,
    width=12,
    height=12,
    ramp_run=30,
    tip_height=2.5,
    small_bore=5,
    large_bore=6,
    end_pitch=8,
    bore_pitch=30,
):
    outline = s3d.poly(
        [
            (-length / 2, -height / 2),
            (length / 2, -height / 2),
            (length / 2, tip_height - height / 2),
            (length / 2 - ramp_run, height / 2),
            (-length / 2, height / 2),
        ]
    )
    arm = s3d.at(s3d.extrude(name, outline, width, both=True), rx=90)
    drill_arm(arm, small_bore, large_bore, -length / 2 + end_pitch, bore_pitch)
    return arm


def drill_arm(arm, small_d, large_d, first_x, pitch):
    s3d.hole(arm, small_d, on=(first_x, 0))
    s3d.hole(arm, large_d, on=(first_x + pitch, 0))
