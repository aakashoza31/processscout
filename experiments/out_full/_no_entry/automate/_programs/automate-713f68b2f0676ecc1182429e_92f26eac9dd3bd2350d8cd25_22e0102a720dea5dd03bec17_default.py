import math
import sand3d as s3d


def wagon():
    left_wheel_carrier = left_wheel_carrier_body()
    part_a_body = spinning_body(left_wheel_carrier, "part_a_body", x=-45.24, y=9.78, z=18.23, rx=90)
    right_wheel_carrier = right_wheels(part_a_body, "right_wheel_carrier", z=32.08)
    left_rear_wheel_carrier = left_rear_wheel(part_a_body, "left_rear_wheel_carrier", x=92.54, y=0.2, z=-0.21)
    right_rear_wheel_carrier = right_wheels(part_a_body, "right_rear_wheel_carrier", x=92.54, y=0.2, z=32.29)
    return s3d.assembly(
        "wagon", left_wheel_carrier, part_a_body, right_wheel_carrier, left_rear_wheel_carrier, right_rear_wheel_carrier
    )


def spinning_body(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(part_a_body_function(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def right_wheels(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(wheel_carrier_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def left_rear_wheel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(left_rear_wheel_carrier_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def left_wheel_carrier_body():
    piece = s3d.transform(left_wagon_wheel("left_wagon_wheel_1"), x=-45.24, y=16.03, z=18.23)
    return s3d.group("left_wheel_carrier", piece)


def part_a_body_function(name):
    piece = s3d.transform(wagon_chassis(f"{name}_piece"), x=45.24, y=6.31, z=9.79, rx=-90)
    return s3d.group(name, piece)


def wheel_carrier_body(name):
    piece = s3d.transform(right_wagon_wheel(f"{name}_piece"), z=-6.25, rx=-90)
    return s3d.group(name, piece)


def left_rear_wheel_carrier_body(name):
    piece = s3d.transform(left_wagon_wheel(f"{name}_piece"), z=-6.25, rx=-90)
    return s3d.group(name, piece)


def left_wagon_wheel(
    name,
    diameter=36.4,
    width=12.5,
    rim_bore=25,
    rim_depth=5,
    hub_d=10,
    axle_d=6.2,
    cap_d=6.18,
    bore_d=3,
    spoke_width=2.4,
    spoke_depth=1,
):
    front = width / 2
    rim_start = front - rim_depth
    wheel = s3d.at(s3d.extrude(name, s3d.circle(diameter), rim_depth), z=rim_start)
    s3d.hole(wheel, rim_bore)
    hub = s3d.at(s3d.extrude("hub", s3d.circle(hub_d), rim_depth / 2), z=rim_start)
    axle = s3d.at(s3d.extrude("axle", s3d.circle(axle_d), width - rim_depth), z=-front)
    cap = s3d.at(s3d.extrude("cap", s3d.circle(cap_d), rim_depth / 2), z=front - rim_depth / 2)
    spokes = wheel_spokes(rim_bore, hub_d, spoke_width, spoke_depth, front - rim_depth / 2)
    s3d.join(wheel, hub, axle, cap, spokes)
    blind_axle_bore(wheel, bore_d, front, width - rim_depth / 2)
    return s3d.transform(wheel, rx=-90)


def wheel_spokes(rim_bore, hub_d, width, depth, face_z):
    length = (rim_bore - hub_d) / 2 + width / 2
    radius = (rim_bore + hub_d) / 4
    tool = s3d.extrude("spoke", s3d.rect(length, width), depth)
    vertical = s3d.at(s3d.copy(tool), on=s3d.ring(2, radius, start=90), z=face_z - depth)
    diagonal = s3d.at(tool, on=s3d.ring(4, radius, start=45), z=face_z - depth)
    return vertical + diagonal


def blind_axle_bore(wheel, diameter, front, depth):
    return s3d.hole(wheel, diameter, on=s3d.Frame((0, 0, -front), normal=(0, 0, -1)), depth=depth)


def wagon_chassis(
    name,
    length=150,
    width=20,
    height=20,
    slope=0.14,
    axis_z=-4.95,
    bottom=-10.21,
    end_radius=5,
    bore_d=10,
    bore_start=25,
    bore_z=2.23,
    axle_d=4.5,
    rear_axle=-45.24,
    front_axle=47.3,
):
    radius = width / 2
    profile = s3d.poly(
        [
            (height * 2, -radius),
            (0, -radius),
            s3d.arc(center=(0, 0), r=radius, start=270, end=90),
            (height * 2, radius),
        ]
    )
    chassis = s3d.at(
        s3d.extrude(name, profile, length * 2, both=True),
        ry=90 - math.degrees(math.asin(slope)),
        z=axis_z,
    )
    envelope = s3d.extrude("envelope", s3d.rect(length, width, r=end_radius), height)
    envelope = s3d.fillet(envelope, end_radius, edges="top")
    envelope = s3d.at(envelope, z=bottom)
    chassis = s3d.intersect(chassis, envelope)
    chassis = axle_bore(chassis, axle_d, rear_axle, -6.31)
    chassis = axle_bore(chassis, axle_d, front_axle, -6.11)
    bore_length = length / 2 - bore_start
    s3d.hole(
        chassis, bore_d, on=s3d.Frame((bore_start + bore_length / 2, 0, bore_z), normal=(1, 0, 0)), depth=bore_length
    )
    return chassis


def axle_bore(ob, diameter, x, z):
    return s3d.hole(ob, diameter, on=s3d.Frame((x, 0, z), normal=(0, 1, 0)))


def right_wagon_wheel(
    name,
    outer_d=36.4,
    width=12.5,
    bore_d=3,
    rim_inner_d=25,
    axle_d=6.2,
    rim_width=5,
    hub_d=10,
    spoke_width=2.4,
    spoke_depth=1,
    spoke_radius=8.73,
):
    back = -width / 2
    rim = s3d.at(s3d.cylinder(name, outer_d, rim_width), z=back)
    s3d.hole(rim, rim_inner_d)
    hub = s3d.at(s3d.cylinder("hub", hub_d, rim_width / 2), z=back + rim_width / 2)
    axle = s3d.at(s3d.cylinder("axle", axle_d, width - rim_width), z=back + rim_width)
    rear = s3d.at(s3d.cylinder("rear boss", axle_d - 0.02, rim_width / 2), z=back)
    spoke = s3d.extrude("spoke", s3d.rect(rim_inner_d - hub_d, spoke_width), spoke_depth)
    diagonals = s3d.at(s3d.copy(spoke), on=s3d.ring(4, spoke_radius, start=45), z=back + rim_width / 2)
    verticals = s3d.at(spoke, on=s3d.ring(2, spoke_radius, start=90), z=back + rim_width / 2)
    s3d.join(rim, hub, axle, rear, diagonals, verticals)
    drill_axle(rim, bore_d, width - rim_width / 2)
    return s3d.transform(rim, rx=-90)


def drill_axle(wheel, diameter, depth):
    s3d.hole(wheel, diameter, depth=depth, on=wheel.face("+Z"))
