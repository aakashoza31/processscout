import math
import sand3d as s3d


def swivel_ball_joint():
    outer_housing = outer_housing_body()
    part_b_body = retaining_ring(outer_housing, "part_b_body", x=0.1, z=13.06, ry=-90)
    rotating_shell = shell(part_b_body, "rotating_shell", z=14.08, rz=90)
    return s3d.assembly("swivel_ball_joint", outer_housing, part_b_body, rotating_shell)


def retaining_ring(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_b_body = s3d.at(part_b_body_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", part_b_body, frame, kind="continuous")
    return part_b_body


def shell(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_shell = s3d.at(rotating_shell_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_shell, frame, kind="continuous")
    return rotating_shell


def outer_housing_body():
    front_shell_piece = s3d.transform(front_shell("outer_housing_piece"), x=7.05, y=0, z=13.06, rx=180, ry=0, rz=180)
    return s3d.group("outer_housing", front_shell_piece)


def part_b_body_body(name):
    part_b_body_piece = s3d.transform(part_b(f"{name}_piece"), x=0, y=0, z=0, rx=0, ry=90, rz=0)
    return s3d.group(name, part_b_body_piece)


def rotating_shell_body(name):
    rotating_shell_piece = s3d.transform(rear_shell(f"{name}_piece"), x=0, y=0, z=-7.94, rx=0, ry=-90, rz=-90)
    return s3d.group(name, rotating_shell_piece)


def front_shell(
    name,
    length=13.89,
    diameter=26.01,
    rear_bore=11,
    rear_depth=5.92,
    web=1.47,
    pilot=4,
    mouth=21,
    lip=2,
    flats=14.72,
    blend=0.3,
):
    radius = diameter / 2
    rear_radius = rear_bore / 2 + blend
    sag = radius - rear_radius
    curve_radius = (length * length + sag * sag) / (2 * sag)
    center_radius = radius - curve_radius
    start_angle = -math.degrees(math.asin(length / curve_radius))
    profile = s3d.poly(
        [
            (0, -length / 2),
            (rear_radius, -length / 2),
            s3d.arc(center=(center_radius, length / 2), r=curve_radius, start=start_angle, end=0),
            (0, length / 2),
        ]
    )
    shell = s3d.at(s3d.revolve(name, profile), ry=90)
    rear_end = -length / 2 + rear_depth + blend
    front_end = rear_end + web
    bore_feature(shell, rear_bore, -length / 2, rear_depth + blend, -1)
    bore_feature(shell, pilot, length / 2, length, 1)
    bore_feature(shell, mouth, length / 2, lip, 1)
    socket_feature(shell, flats, front_end, length / 2 - lip)
    return shell


def bore_feature(ob, diameter, x, depth, direction):
    return s3d.hole(ob, diameter, on=s3d.Frame((x, 0, 0), normal=(direction, 0, 0)), depth=depth)


def socket_feature(ob, flats, bottom, top):
    profile = s3d.polygon(6, flats / math.cos(math.radians(30)))
    frame = s3d.Frame((top, 0, 0), normal=(1, 0, 0)).turn(rz=90)
    return s3d.pocket(ob, profile, depth=top - bottom, on=frame)


def part_b(name, length=4, diameter=20.6, flat_radius=7.36):
    outside = s3d.at(s3d.extrude(name, s3d.circle(diameter), length, both=True), ry=90)
    bore_profile = s3d.polygon(6, flat_radius * 2 / 0.866)
    bore = s3d.at(s3d.extrude("hex_bore", bore_profile, length * 2, both=True), ry=90)
    s3d.cut(outside, bore)
    return outside


def rear_shell(
    name, length=15.88, diameter=26.04, entry_d=21, entry_depth=3.8, socket_depth=5, socket_flat=14.72, bore_d=4
):
    radius = diameter / 2
    dome_length = length + bore_d / 20
    outer = s3d.at(s3d.sphere(name, diameter), z=-radius)
    outer = s3d.scale(outer, (dome_length / radius, 1, 1))
    outer = s3d.transform(outer, x=-length / 2)
    clip = s3d.extrude("trim", s3d.rect(length, diameter), diameter, both=True)
    part = s3d.intersect(outer, clip)
    part = rear_socket(
        part,
        length=length,
        entry_d=entry_d,
        entry_depth=entry_depth,
        socket_depth=socket_depth,
        socket_flat=socket_flat,
    )
    part = s3d.hole(part, bore_d, on=s3d.Frame(origin=(length / 2, 0, 0), normal=(1, 0, 0)))
    return part


def rear_socket(part, *, length, entry_d, entry_depth, socket_depth, socket_flat):
    rear = s3d.Frame(origin=(-length / 2, 0, 0), normal=(-1, 0, 0))
    s3d.hole(part, entry_d, depth=entry_depth, on=rear)
    hexagon = s3d.polygon(6, socket_flat * 2 / (3**0.5))
    s3d.pocket(part, hexagon, depth=entry_depth + socket_depth, on=rear.turn(rz=90))
    return part
