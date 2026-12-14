import math
import sand3d as s3d


def electric_motor():
    part_a = part_a_body()
    rotor = spinning_rotor(part_a, "rotor", x=0.03, y=99.98, z=151.23, rx=90, ry=62.31)
    return s3d.assembly("electric_motor", part_a, rotor, rotor=rotor)


def spinning_rotor(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotor = s3d.at(rotor_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotor, frame, kind="continuous")
    return rotor


def part_a_body():
    motor_end_bell_1 = s3d.transform(motor_end_bell("motor_end_bell_1"), x=0.03, y=127.48, z=151.23, rx=180, ry=0, rz=0)
    motor_stator_piece = s3d.transform(motor_stator("motor_stator"), x=0.03, y=-0.02, z=151.23, rx=0, ry=0, rz=0)
    motor_end_bell_2 = s3d.transform(motor_end_bell("motor_end_bell_2"), x=0.03, y=-127.52, z=151.23, rx=0, ry=0, rz=0)
    return s3d.group("part_a_body", motor_end_bell_1, motor_stator_piece, motor_end_bell_2)


def rotor_body(name):
    rotor_motor_shaft = s3d.transform(motor_shaft(f"{name}_motor_shaft"), x=0, y=0, z=100, rx=90, ry=0, rz=0)
    rotor_cooling_fan = s3d.transform(cooling_fan(f"{name}_cooling_fan"), x=0, y=0, z=100, rx=-90, ry=0, rz=0)
    return s3d.group(name, rotor_motor_shaft, rotor_cooling_fan)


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
            s3d.spline([(radius, 0), (radius * 0.75, length * 0.5), (0, length)], tangents=((0, 1), (-1, 1))),
            (0, 0),
        ]
    )
    return s3d.revolve(name, profile)


def motor_stator(name):
    ob = s3d.extrude(name, s3d.circle(300.0), 100.0, both=True)
    s3d.hole(ob, 240.0)
    return s3d.at(ob, rx=90)


def motor_shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(30.0), 200.0, both=True), rx=90)


def cooling_fan(
    name,
    diameter=216,
    depth=100,
    bore_d=156,
    hub_d=40,
    shaft_d=30,
    slot_length=88.54,
    slot_width=10,
    slot_radius=88,
    blade_width=10,
    blade_twist=-180,
    blade_phase=-4,
):
    rim = s3d.extrude(name, s3d.circle(diameter), depth, both=True)
    s3d.hole(rim, bore_d)
    rim = ventilation_slots(rim, slot_length, slot_width, slot_radius, depth)
    hub = s3d.extrude("hub", s3d.circle(hub_d), depth, both=True)
    s3d.hole(hub, shaft_d)
    blades = fan_blades(hub_d, bore_d, depth, blade_width, blade_twist, blade_phase)
    return s3d.at(s3d.join(rim, hub, blades), rx=90)


def ventilation_slots(ob, length, width, radius, depth):
    tool = s3d.extrude("vent", s3d.rect(length, width), depth, both=True)
    tool = s3d.at(tool, y=radius)
    return s3d.cut(ob, s3d.at(tool, on=s3d.ring(6, 0)))


def fan_blades(hub_d, bore_d, depth, width, twist, phase):
    outline = s3d.poly(
        [
            (-width / 4, hub_d / 2 - 1),
            (width / 4, hub_d / 2 - 1),
            (width / 2, bore_d / 2 + 1),
            (-width / 2, bore_d / 2 + 1),
        ]
    )
    blade = s3d.extrude("blade", outline, depth, twist=twist)
    blade = s3d.at(blade, z=-depth / 2, rz=phase - twist / 2)
    return s3d.at(blade, on=s3d.ring(4, 0))
