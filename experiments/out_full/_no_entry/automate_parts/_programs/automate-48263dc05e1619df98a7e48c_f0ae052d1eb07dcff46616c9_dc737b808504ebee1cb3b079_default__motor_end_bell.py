import math

import sand3d as s3d


def motor_end_bell_alone():
    b0 = motor_end_bell_body()
    return s3d.assembly("motor_end_bell_alone", b0)


def motor_end_bell_body():
    return s3d.group(
        "motor_end_bell_body",
        s3d.transform(motor_end_bell("motor_end_bell"), x=0, y=0, z=125, rx=0, ry=0, rz=0),
    )


def motor_end_bell(
    name,
    diameter=240,
    length=255,
    barrel_d=176,
    wall=10,
    barrel_l=190,
    mouth_l=55,
    vane_l=45,
    hub_d=40,
    bore_d=30,
    blade_angle=17,
):
    rear = -length / 2
    shoulder = rear + barrel_l
    front = length / 2
    seat = front - mouth_l
    start = seat - vane_l
    barrel = s3d.at(s3d.cylinder(name, barrel_d, barrel_l), y=shoulder, rx=90)
    flange = s3d.at(s3d.cylinder("flange", diameter, length - barrel_l), y=front, rx=90)
    part = s3d.join(barrel, flange)
    part = axial_bore(part, barrel_d - 2 * wall, rear, seat)
    part = axial_bore(part, diameter - 2 * wall, seat, front)
    hub = s3d.at(s3d.cylinder("boss", hub_d, vane_l), y=seat, rx=90)
    hub = axial_bore(hub, bore_d, start, seat)
    blade = vane("vane", hub_d / 2, barrel_d / 2 - wall, vane_l, blade_angle)
    blades = s3d.at(blade, on=s3d.ring(4, 0))
    rotor = s3d.join(blades[0], blades[1:])
    rotor = s3d.at(rotor, y=start, rx=-90)
    nose = nose_cap("nose", hub_d / 2, vane_l)
    nose = s3d.at(nose, y=start, rx=90)
    return s3d.join(part, hub, rotor, nose)


def axial_bore(ob, diameter, low, high):
    return s3d.hole(ob, diameter, on=s3d.Frame((0, high, 0), (0, 1, 0)), depth=high - low)


def vane(name, inner_r, outer_r, length, angle):
    a = math.radians(angle)
    profile = s3d.poly(
        [
            (inner_r, 0),
            (outer_r, 0),
            s3d.arc(center=(0, 0), r=outer_r, start=0, end=angle),
            (inner_r * math.cos(a), inner_r * math.sin(a)),
            s3d.arc(center=(0, 0), r=inner_r, start=angle, end=0),
        ]
    )
    return s3d.extrude(name, profile, length, twist=180)


def nose_cap(name, radius, length):
    profile = s3d.poly(
        [
            (0, 0),
            (radius, 0),
            s3d.spline(
                [(radius, 0), (radius * 0.75, length * 0.5), (0, length)],
                tangents=((0, 1), (-1, 1)),
            ),
            (0, 0),
        ]
    )
    return s3d.revolve(name, profile)
