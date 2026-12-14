import math

import sand3d as s3d


def rotor_wheel_mate_alone():
    b0 = rotor_wheel_mate_body()
    return s3d.assembly("rotor_wheel_mate_alone", b0)


def rotor_wheel_mate_body():
    return s3d.group(
        "rotor_wheel_mate_body",
        s3d.transform(rotor_wheel_mate("rotor_wheel_mate"), x=0, y=0, z=54.51, rx=0, ry=0, rz=0),
    )


def rotor_wheel_mate(
    name,
    width=15,
    main_d=70,
    bore_d=40,
    recess_depth=5,
    main_y=-16.3,
    main_z=-19.5,
    a_d=38.65,
    a_y=31.97,
    a_z=-2.16,
    b_d=43.8,
    b_y=21.43,
    b_z=19.76,
    c_d=44.11,
    c_y=0.56,
    c_z=32.45,
    recess_arc=210,
    chord_tilt=20,
):
    wheel = round_lobe(name, main_d, width, main_y, main_z)
    a = round_lobe("lower lobe", a_d, width, a_y, a_z)
    b = round_lobe("middle lobe", b_d, width, b_y, b_z)
    c = round_lobe("upper lobe", c_d, width, c_y, c_z)
    wheel = s3d.join(wheel, a, b, c)
    return d_recess(wheel, bore_d, recess_depth, width, main_y, main_z, recess_arc, chord_tilt)


def round_lobe(name, diameter, width, y, z):
    return s3d.at(s3d.extrude(name, s3d.circle(diameter), width, both=True), ry=90, y=y, z=z)


def d_recess(wheel, diameter, depth, width, y, z, arc_angle, tilt):
    start = 90 - tilt + (360 - arc_angle) / 2
    end = start + arc_angle
    r = diameter / 2
    profile = s3d.poly(
        [
            (r * math.cos(math.radians(start)), r * math.sin(math.radians(start))),
            s3d.arc(center=(0, 0), r=r, start=start, end=end),
        ]
    )
    return s3d.pocket(
        wheel, profile, depth=depth, on=s3d.Frame((-width / 2, y, z), normal=(-1, 0, 0))
    )
