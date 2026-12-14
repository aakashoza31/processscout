import math
import sand3d as s3d


def toy_car():
    left_front_wheel_mount = left_front_wheel_mount_body()
    car_body_group = group(left_front_wheel_mount, "car_body_group", x=48.61, y=15.03, z=18.51, rx=90)
    left_rear_wheel_mount = wheel(car_body_group, "left_rear_wheel_mount", x=-86.89, y=-0.28)
    right_front_wheel_mount = wheel_mount(car_body_group, "right_front_wheel_mount", x=-86.89, y=-0.28, z=42.5)
    right_rear_wheel_mount = wheel_mount(car_body_group, "right_rear_wheel_mount", y=-0.27, z=42.5)
    return s3d.assembly(
        "toy_car",
        left_front_wheel_mount,
        car_body_group,
        left_rear_wheel_mount,
        right_front_wheel_mount,
        right_rear_wheel_mount,
    )


def group(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    group_body = s3d.at(car_body_group_body(name), on=frame)
    s3d.joint(f"{name}_spin", group_body, frame, kind="continuous")
    return group_body


def wheel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    wheel_body = s3d.at(left_rear_wheel_mount_body(name), on=frame)
    s3d.joint(f"{name}_spin", wheel_body, frame, kind="continuous")
    return wheel_body


def wheel_mount(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    mount_body = s3d.at(wheel_mount_body(name), on=frame)
    s3d.joint(f"{name}_spin", mount_body, frame, kind="continuous")
    return mount_body


def left_front_wheel_mount_body():
    left_front_wheel_piece = s3d.transform(left_front_wheel("left_front_wheel_1"), x=48.61, y=21.28, z=18.51)
    return s3d.group("left_front_wheel_mount", left_front_wheel_piece)


def car_body_group_body(name):
    piece = s3d.transform(part_a(f"{name}_piece"), x=-48.57, y=22.23, z=15, rx=-90)
    return s3d.group(name, piece)


def left_rear_wheel_mount_body(name):
    piece = s3d.transform(left_front_wheel(f"{name}_piece"), z=-6.25, rx=-90)
    return s3d.group(name, piece)


def wheel_mount_body(name):
    piece = s3d.transform(right_front_wheel(f"{name}_piece"), z=-6.25, rx=-90)
    return s3d.group(name, piece)


def left_front_wheel(
    name,
    outer_d=36.4,
    width=12.5,
    opening_d=25,
    rim_depth=5,
    hub_d=10,
    axle_d=6.2,
    nose_d=6.18,
    bore_d=3,
    spoke_width=2.4,
    spoke_depth=1,
):
    front = width / 2
    rim_back = front - rim_depth
    hub_depth = rim_depth / 2
    spoke_y = rim_back + hub_depth - spoke_depth / 2
    rim = s3d.extrude(name, s3d.circle(outer_d), rim_depth, both=True)
    rim = s3d.hole(rim, opening_d)
    rim = s3d.at(rim, rx=90, y=front - rim_depth / 2)
    hub = s3d.at(
        s3d.extrude("hub", s3d.circle(hub_d), hub_depth, both=True),
        rx=90,
        y=rim_back + hub_depth / 2,
    )
    nose = s3d.at(
        s3d.extrude("nose", s3d.circle(nose_d), hub_depth, both=True),
        rx=90,
        y=front - hub_depth / 2,
    )
    shaft_length = width - rim_depth
    axle = s3d.at(
        s3d.extrude("axle", s3d.circle(axle_d), shaft_length, both=True),
        rx=90,
        y=-front + shaft_length / 2,
    )
    wheel_shape = s3d.join(rim, hub, nose, axle)
    wheel_shape = add_spokes(wheel_shape, opening_d, hub_d, spoke_width, spoke_depth, spoke_y)
    return s3d.hole(wheel_shape, bore_d, depth=width - hub_depth, on=s3d.Frame((0, -front, 0), normal=(0, -1, 0)))


def add_spokes(wheel_shape, opening_d, hub_d, width, depth, y):
    length = (opening_d - hub_d) / 2 + width / 2
    radius = (opening_d + hub_d) / 4
    spoke = s3d.extrude("spoke", s3d.rect(length, width), depth, both=True)
    plane = s3d.Frame((0, y, 0), normal=(0, 1, 0))
    diagonal = s3d.at(s3d.copy(spoke), on=s3d.ring(4, radius, start=45, on=plane))
    vertical = s3d.at(spoke, on=s3d.ring(2, radius, start=90, on=plane))
    return s3d.join(wheel_shape, diagonal, vertical)


def part_a(
    name,
    w=150,
    d=60,
    base=-26.475,
    peak=16.355,
    arch_d=40.55,
    axle_d=4,
    wheel_pitch=86.89,
    slot_d=10,
):
    left = -76.55
    right = left + w
    outline = s3d.poly(
        [
            (left, base),
            (left, -8.5),
            s3d.spline([(left, -8.5), (-68, -5), (-48, -1), (-10, 2.8)], tangents=((1, 0.3), (1, 0.1))),
            (11, peak),
            s3d.spline(
                [(11, peak), (28, 15.8), (43, 13.5), (60, 8.5), (right, 2)],
                tangents=((1, 0), (1, -0.4)),
            ),
            (right, base),
        ]
    )
    ob = s3d.extrude(name, outline, d, both=True)
    ob = s3d.transform(ob, rx=90)
    wheel_recesses(ob, arch_d, axle_d, wheel_pitch, d, base)
    s3d.hole(ob, slot_d, on=s3d.Frame((right, 0, -11.89), normal=(1, 0, 0)), depth=w / 3)
    return ob


def wheel_recesses(ob, diameter, axle, pitch, depth, base):
    centers = s3d.grid(2, 1, pitch, on=s3d.Frame((5.125, depth / 2, base + 3.975), normal=(0, 1, 0), up=(0, 0, 1)))
    s3d.hole(ob, diameter, on=centers, depth=depth / 4)
    opposite = s3d.grid(
        2,
        1,
        pitch,
        on=s3d.Frame((5.125, -depth / 2, base + 3.975), normal=(0, -1, 0), up=(0, 0, 1)),
    )
    s3d.hole(ob, diameter, on=opposite, depth=depth / 4)
    s3d.hole(ob, axle, on=centers)


def right_front_wheel(
    name,
    diameter=36.4,
    width=12.5,
    rim_bore=25,
    rim_depth=5,
    hub_d=10,
    shaft_d=6.2,
    back_d=6.18,
    bore_d=3,
    spoke_width=2.4,
    web=1,
):
    rim = s3d.tube(name, diameter, rim_bore, rim_depth)
    rim = s3d.at(rim, z=-width / 2)
    hub_depth = rim_depth / 2
    hub = s3d.at(s3d.cylinder("hub", hub_d, hub_depth), z=-width / 2 + hub_depth)
    shaft = s3d.at(s3d.cylinder("axle", shaft_d, width - rim_depth), z=-width / 2 + rim_depth)
    back = s3d.at(s3d.cylinder("back", back_d, hub_depth), z=-width / 2)
    wheel_shape = s3d.join(rim, hub, shaft, back)
    wheel_shape = right_front_wheel_add_spokes(wheel_shape, rim_bore, hub_d, spoke_width, web, -width / 2 + hub_depth)
    wheel_shape = s3d.hole(wheel_shape, bore_d, depth=width - hub_depth, on=s3d.Frame((0, 0, width / 2)))
    return s3d.transform(wheel_shape, rx=-90)


def right_front_wheel_add_spokes(wheel_shape, rim_bore, hub_d, spoke_width, web, height):
    length = (rim_bore - hub_d) / 2 + web
    radius = (rim_bore + hub_d) / 4
    diagonal = s3d.box("diagonal", length, spoke_width, web)
    diagonal = s3d.at(diagonal, on=s3d.ring(4, radius, start=45), z=height)
    vertical = s3d.box("vertical", length, spoke_width, web)
    vertical = s3d.at(vertical, on=s3d.ring(2, radius, start=90), z=height)
    return s3d.join(wheel_shape, diagonal, vertical)
