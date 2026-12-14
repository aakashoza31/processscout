import math

import sand3d as s3d


def handwheel_spokes_alone():
    b0 = handwheel_spokes_body()
    return s3d.assembly("handwheel_spokes_alone", b0)


def handwheel_spokes_body():
    return s3d.group(
        "handwheel_spokes_body",
        s3d.transform(handwheel_spokes("handwheel_spokes"), x=0, y=0, z=20, rx=0, ry=0, rz=0),
    )


def handwheel_spokes(
    name,
    *,
    wheel_d=240,
    flange_d=56,
    boss_d=40,
    height=40,
    spoke_t=12,
    spoke_w=28,
    bore_d=17,
    screw_d=6,
    centre_y=-24,
    spoke_z=-12,
):
    flange = s3d.at(
        s3d.extrude(name, s3d.circle(flange_d), spoke_t, both=True), y=centre_y, z=spoke_z
    )
    boss = s3d.at(s3d.extrude(name + "_boss", s3d.circle(boss_d), height, both=True), y=centre_y)
    arm = s3d.extrude(name + "_spoke", s3d.slot(spoke_w, spoke_t), wheel_d / 2)
    arms = s3d.at(arm, on=s3d.ring(3, 0, on=s3d.Frame((0, centre_y, spoke_z))), rx=-90)
    ob = s3d.join(flange, boss, arms)
    limit = s3d.at(s3d.extrude(name + "_limit", s3d.circle(wheel_d), height, both=True), y=centre_y)
    ob = s3d.intersect(ob, limit)
    s3d.hole(ob, bore_d, on=s3d.Frame((0, centre_y, height / 2)), depth=height)
    s3d.hole(
        ob,
        screw_d,
        on=s3d.Frame((0, centre_y + boss_d / 2, height / 4), normal=(0, 1, 0)),
        depth=boss_d / 2,
    )
    return ob
