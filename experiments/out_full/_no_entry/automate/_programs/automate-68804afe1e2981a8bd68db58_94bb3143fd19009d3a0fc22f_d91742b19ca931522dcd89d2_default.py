import math
import sand3d as s3d


def guarded_cup():
    cup_base = cup_base_body()
    guard_carriage = carriage(cup_base, "guard_carriage", x=2.4, y=0.02, z=57.2)
    return s3d.assembly("guarded_cup", cup_base, guard_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    guard_carriage = s3d.at(guard_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", guard_carriage, frame, kind="continuous")
    return guard_carriage


def cup_base_body():
    cup_piece = s3d.at(cup("cup_base_piece"), x=2.4, y=0.02, z=25.45, rx=0, ry=0, rz=0.5)
    return s3d.group("cup_base", cup_piece)


def guard_carriage_body(name):
    guard_carriage_piece = s3d.transform(rotating_guard(f"{name}_piece"), x=-2.41, y=0, z=58.06, rx=0, ry=0, rz=0)
    return s3d.group(name, guard_carriage_piece)


def rotating_guard(
    name,
    height=133.3,
    shaft_d=95.25,
    bore_d=88.9,
    collar_h=12.7,
    wall_t=1.6,
    cone_angle=5.11,
    edge_angle=20.5,
    edge_x=-6.0,
    center_x=2.41,
):
    bottom = -70.76
    foot = s3d.at(s3d.extrude(name, s3d.circle(shaft_d), collar_h), x=center_x, z=bottom)
    s3d.hole(foot, bore_d)
    wall = guard_wall(height - collar_h, shaft_d / 2, wall_t, cone_angle, edge_angle, edge_x)
    wall = s3d.at(wall, x=center_x, z=bottom + collar_h)
    return s3d.join(foot, wall)


def guard_wall(h, radius, thickness, taper_angle, opening_angle, opening_x):
    top_r = radius + h * math.tan(math.radians(taper_angle))
    wall = s3d.revolve(
        "guard_wall",
        s3d.poly([(radius - thickness, 0), (radius, 0), (top_r, h), (top_r - thickness, h)]),
    )
    plane = s3d.Frame(
        (opening_x, 0, 0),
        normal=(-math.cos(math.radians(opening_angle)), 0, -math.sin(math.radians(opening_angle))),
    )
    return s3d.split(wall, plane, keep="above")


def cup(name):
    ob = s3d.extrude(name, s3d.circle(87.63), 50.8, both=True)
    s3d.hole(ob, 78.74)
    return s3d.at(ob)


def cup_base_body():
    cup_piece = cup("cup_base_piece")
    cup_piece = s3d.transform(cup_piece, x=2.4, y=0.02, z=25.45, rz=0.5)
    return s3d.group("cup_base", cup_piece)
