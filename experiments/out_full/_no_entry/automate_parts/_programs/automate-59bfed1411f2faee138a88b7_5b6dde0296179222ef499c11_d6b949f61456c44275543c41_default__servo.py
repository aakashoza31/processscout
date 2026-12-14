import math

import sand3d as s3d


def servo_alone():
    b0 = servo_body()
    return s3d.assembly("servo_alone", b0)


def servo_body():
    return s3d.group(
        "servo_body",
        s3d.transform(servo("servo"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def servo(
    name,
    w=54.5,
    d=39,
    h=20,
    ear_w=7,
    ear_t=2.5,
    ear_y=8.75,
    bore_d=4.5,
    bore_pitch=49,
    bore_z=5,
    cap_t=2,
    cap_r=10,
    shaft_x=-10.11,
    small_x=10.65,
    small_d=12,
    boss_d=12.8,
    tip_d=11.15,
    boss_t=1,
    tip_t=0.5,
):
    core_w = w - 2 * ear_w
    front = d / 2 - cap_t - boss_t - tip_t
    body = s3d.at(
        s3d.extrude(name, s3d.rect(core_w, front + d / 2), h, both=True), y=(front - d / 2) / 2
    )
    flange = s3d.extrude("mounting flange", s3d.rect(w, h), ear_t, both=True)
    mounting_slots(flange, bore_d, bore_pitch, bore_z, w)
    flange = s3d.at(flange, rx=90, y=ear_y)
    s3d.join(body, flange)
    cover = front_cover("cover", shaft_x, small_x, cap_r, small_d, h - 2 * boss_t, cap_t)
    cover = s3d.at(cover, rx=90, y=front + cap_t)
    s3d.join(body, cover)
    boss = s3d.at(
        s3d.cylinder("output boss", boss_d, boss_t), rx=90, x=shaft_x, y=front + cap_t + boss_t
    )
    tip = s3d.at(s3d.cylinder("output tip", tip_d, tip_t), rx=90, x=shaft_x, y=d / 2)
    return s3d.join(body, boss, tip)


def mounting_slots(ob, diameter, pitch, z_pitch, width):
    s3d.hole(ob, diameter, on=s3d.grid(2, 2, pitch, 2 * z_pitch))
    gap = (width - pitch) / 2
    s3d.pocket(
        ob,
        s3d.rect(2 * gap, diameter / 2),
        on=s3d.grid(2, 2, width, 2 * z_pitch, on=ob.face("top")),
    )


def front_cover(name, large_x, small_x, radius, small_d, height, thickness):
    plate = s3d.at(
        s3d.extrude(name, s3d.rect(small_x - large_x, height), thickness), x=(large_x + small_x) / 2
    )
    large = s3d.at(s3d.cylinder("large lobe", 2 * radius, thickness), x=large_x)
    small = s3d.at(s3d.cylinder("small lobe", small_d, thickness), x=small_x)
    return s3d.join(plate, large, small)
