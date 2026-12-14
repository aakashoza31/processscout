import math
import sand3d as s3d


def rotary_index_table():
    stationary_base = stationary_base_body()
    rotating_wheel = geneva_wheel(stationary_base, "rotating_wheel", y=-4.56, z=45.04)
    return s3d.assembly("rotary_index_table", stationary_base, rotating_wheel)


def geneva_wheel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_wheel = s3d.at(rotating_wheel_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_wheel, frame, kind="continuous")
    return rotating_wheel


def stationary_base_body():
    mounting_plate_piece = s3d.transform(
        mounting_plate("mounting_plate_piece"), x=1.17, y=-3.39, z=22.54, rx=0, ry=0, rz=0
    )
    return s3d.group("stationary_base", mounting_plate_piece)


def rotating_wheel_body(name):
    piece = s3d.transform(star_wheel(f"{name}_piece"), x=0, y=6.04, z=-7.5, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def star_wheel(
    name,
    diameter=250,
    thickness=25,
    bore_d=102,
    notch_width=75,
    notch_floor=85,
    corner_r=10,
    edge_r=5,
    center_y=-6.04,
):
    wheel = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    wheel = notch_pattern(wheel, diameter, thickness, notch_width, notch_floor, corner_r)
    s3d.hole(wheel, bore_d)
    s3d.fillet(wheel, edge_r, edges="top bottom")
    return s3d.at(wheel, y=center_y)


def notch_pattern(wheel, diameter, thickness, width, floor, radius):
    tool = s3d.extrude("notch", s3d.rect(diameter, width), thickness * 2, both=True)
    tools = s3d.at(tool, on=s3d.ring(5, floor + diameter / 2, start=270))
    s3d.cut(wheel, tools)
    s3d.fillet(wheel, radius, edges="notch.side")
    return wheel


def mounting_plate(name, w=250, d=250, t=20, boss_d=100, boss_h=25, hole_d=10):
    cx = -1.17
    plate = s3d.extrude(name, s3d.rect(w, d, r=10), t, both=True)
    plate = s3d.at(plate, x=cx, y=cx, z=-12.5)
    boss = s3d.at(s3d.cylinder("boss", boss_d, boss_h), x=cx, y=cx, z=-2.5)
    s3d.join(plate, boss)
    corners = s3d.grid(2, 2, w - 25, d - 25).move(x=cx, y=cx)
    s3d.hole(plate, hole_d, on=corners, cbore=(21, 3))
    return plate
