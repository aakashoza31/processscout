import math
import sand3d as s3d


def dragster():
    chassis_structure = chassis_structure_body()
    left_front_wheel_rotor = rotor(chassis_structure, "left_front_wheel_rotor", x=98.46, y=-12.14, z=12.53)
    right_front_wheel_rotor = spinning_rotor(chassis_structure, "right_front_wheel_rotor", x=98.46, y=-12.14, z=55.03)
    return s3d.assembly("dragster", chassis_structure, left_front_wheel_rotor, right_front_wheel_rotor)


def rotor(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    left_front_wheel_rotor = s3d.at(left_front_wheel_rotor_body(name), on=frame)
    s3d.joint(f"{name}_spin", left_front_wheel_rotor, frame, kind="continuous")
    return left_front_wheel_rotor


def spinning_rotor(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    right_front_wheel_rotor = s3d.at(right_front_wheel_rotor_body(name), on=frame)
    s3d.joint(f"{name}_spin", right_front_wheel_rotor, frame, kind="continuous")
    return right_front_wheel_rotor


def chassis_structure_body():
    right_front_wheel_1 = s3d.transform(right_front_wheel("right_front_wheel_1"), x=-110.88, y=-18.39, z=51.12)
    dragster_chassis_piece = s3d.transform(dragster_chassis("dragster_chassis"), x=8.81, y=2.86, z=27.53)
    left_front_wheel_2 = s3d.transform(left_front_wheel("left_front_wheel_2"), x=-110.88, y=24.11, z=51.12)
    return s3d.group("chassis_structure", right_front_wheel_1, dragster_chassis_piece, left_front_wheel_2)


def left_front_wheel_rotor_body(name):
    piece = s3d.transform(left_front_wheel(f"{name}_piece"), x=0, y=0, z=-6.25, rx=-90)
    return s3d.group(name, piece)


def right_front_wheel_rotor_body(name):
    piece = s3d.transform(right_front_wheel(f"{name}_piece"), x=0, y=0, z=-6.25, rx=-90)
    return s3d.group(name, piece)


# part functions copied from the supplied CAD definitions


def right_front_wheel(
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


def dragster_chassis(
    name,
    length=240,
    width=40,
    height=30,
    corner=5,
    window_start=-49.28,
    window_end=27.49,
    web_end=35.42,
    small_end=77.5,
    bore_end=-64.69,
    hole_x=89.65,
    hole_d=4.5,
    slope_drop=30,
):
    left = -length / 2 + 0.31
    right = left + length
    back = -width / 2
    front = width / 2
    outline = s3d.poly(
        [
            (left, front),
            (left, back + corner),
            s3d.arc(center=(left + corner, back + corner), r=corner, start=180, end=270),
            (right, back),
            (right, front - slope_drop),
        ]
    )
    body = s3d.extrude(name, outline, height, both=True)
    body = chassis_window(body, window_start, window_end, left, front, back, slope_drop / length, corner, height)
    body = chassis_window(body, web_end, small_end, left, front, back, slope_drop / length, corner, height)
    body = s3d.hole(body, hole_d, on=s3d.Frame((hole_x, back + corner, height / 2)), depth=height)
    body = s3d.hole(body, corner * 2, on=s3d.Frame((left, 0, 0.26), normal=(-1, 0, 0)), depth=bore_end - left)
    cap = s3d.at(s3d.sphere("bore end", corner * 2), x=bore_end, z=0.26 - corner)
    return s3d.cut(body, cap)


def chassis_window(body, start, end, left, front, back, slope, wall, height):
    profile = s3d.poly(
        [
            (start, back + wall),
            (end, back + wall),
            (end, front - (end - left) * slope - wall),
            (start, front - (start - left) * slope - wall),
        ]
    )
    return s3d.pocket(body, profile, depth=height, on=s3d.Frame((0, 0, height / 2)))


def left_front_wheel(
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
