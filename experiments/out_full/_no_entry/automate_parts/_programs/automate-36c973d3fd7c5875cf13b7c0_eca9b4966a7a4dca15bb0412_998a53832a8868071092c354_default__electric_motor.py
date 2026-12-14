import math

import sand3d as s3d


def electric_motor_alone():
    b0 = electric_motor_body()
    return s3d.assembly("electric_motor_alone", b0)


def electric_motor_body():
    return s3d.group(
        "electric_motor_body",
        s3d.transform(electric_motor("electric_motor"), x=0, y=0, z=23.3, rx=0, ry=0, rz=0),
    )


def electric_motor(
    name,
    body_d=24.4,
    body_h=31.5,
    shaft_d=2,
    shaft_l=8.9,
    boss_d=6.4,
    boss_h=2,
    rim_r=1.5,
    recess=0.5,
    terminal_pitch=17.84,
    terminal_w=2.2,
    terminal_t=1.2,
    terminal_l=4.7,
    overall_h=46.6,
):
    bottom = -overall_h / 2 + terminal_l - recess
    top = bottom + body_h
    case = s3d.at(s3d.extrude(name, s3d.circle(body_d), body_h), z=bottom)
    case = round_case(case, rim_r)
    case = bottom_recess(case, body_d - 2 * recess, recess)
    boss = s3d.at(s3d.cylinder("boss", boss_d, boss_h), z=top)
    output = s3d.at(s3d.cylinder("shaft", shaft_d, shaft_l), z=top + boss_h)
    output = s3d.fillet(output, recess, edges="top")
    terminals = s3d.at(
        s3d.box("terminal", terminal_w, terminal_t, terminal_l),
        on=s3d.grid(2, 1, terminal_pitch),
        z=-overall_h / 2,
    )
    return s3d.join(case, boss, output, terminals)


def round_case(case, radius):
    return s3d.fillet(case, radius, edges="top")


def bottom_recess(case, diameter, depth):
    return s3d.hole(case, diameter, depth=depth, on=case.face("bottom"))
