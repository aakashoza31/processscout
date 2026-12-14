import math

import sand3d as s3d


def crank_arm_alone():
    b0 = crank_arm_body()
    return s3d.assembly("crank_arm_alone", b0)


def crank_arm_body():
    return s3d.group(
        "crank_arm_body",
        s3d.transform(crank_arm("crank_arm"), x=0, y=0, z=3.17, rx=0, ry=0, rz=0),
    )


def crank_arm(name, thickness=6.35, eye_d=19.05, shank_w=6.35, eye_bore=12.7, pin_bore=3.17):
    large_y = -34.93
    small_y = 41.27
    shank_len = small_y - large_y
    eye_r = eye_d / 2
    pin_outer = shank_w
    body = s3d.at(s3d.cylinder(name + "_eye", eye_d, thickness), z=-thickness / 2, y=large_y)
    bar = s3d.at(
        s3d.extrude(name + "_bar", s3d.rect(shank_w, shank_len), thickness, both=True),
        y=(large_y + small_y) / 2,
    )
    tip = s3d.at(s3d.cylinder(name + "_tip", pin_outer, thickness), z=-thickness / 2, y=small_y)
    s3d.join(body, bar, tip)
    s3d.hole(body, eye_bore, on=(0, large_y))
    s3d.hole(body, pin_bore, on=(0, small_y))
    return body
