import math

import sand3d as s3d


def servo_motor_alone():
    b0 = servo_motor_body()
    return s3d.assembly("servo_motor_alone", b0)


def servo_motor_body():
    return s3d.group(
        "servo_motor_body",
        s3d.transform(servo_motor("servo_motor"), x=0, y=0, z=13.35, rx=0, ry=0, rz=0),
    )


def servo_motor(
    name,
    width=12.3,
    depth=22.5,
    height=26.7,
    ear_span=32.4,
    ear_t=2.5,
    ear_z=3.6,
    bore_pitch=27.7,
    mount_d=2.2,
    boss_d=12.19,
    boss_h=4.2,
    boss_y=5.1,
    lobe_d=5.5,
    lobe_y=-1.56,
    output_d=5,
    edge_r=0.4,
):
    top = height / 2 - boss_h
    bottom = -height / 2
    case = s3d.at(
        s3d.extrude(name, s3d.rect(width, depth, r=edge_r), top - bottom, both=True),
        z=(top + bottom) / 2,
    )
    ears = s3d.at(s3d.extrude("ears", s3d.rect(width, ear_span), ear_t, both=True), z=ear_z)
    case = s3d.join(case, ears)
    mounting_holes(case, mount_d, bore_pitch, ear_span, ear_z + ear_t / 2, ear_t)
    boss = s3d.at(
        s3d.extrude("boss", s3d.circle(boss_d), boss_h, both=True), y=boss_y, z=top + boss_h / 2
    )
    lobe = s3d.at(
        s3d.extrude("lobe", s3d.circle(lobe_d), boss_h, both=True), y=lobe_y, z=top + boss_h / 2
    )
    boss = s3d.join(boss, lobe)
    s3d.fillet(boss, edge_r, edges="top")
    case = s3d.join(case, boss)
    s3d.hole(case, output_d, on=s3d.local(case, 0, boss_y, height / 2), depth=boss_h)
    return case


def mounting_holes(ob, diameter, pitch, span, top, thickness):
    frames = s3d.grid(1, 2, 0, pitch, on=s3d.local(ob, 0, 0, top))
    s3d.hole(ob, diameter, on=frames, depth=thickness)
    slit = s3d.at(
        s3d.extrude("slit", s3d.rect(diameter / 2, span - pitch), thickness, both=True),
        y=span / 2,
        z=top - thickness / 2,
    )
    opposite = s3d.transform(s3d.copy(slit), mirror="y")
    s3d.cut(ob, slit, opposite)
