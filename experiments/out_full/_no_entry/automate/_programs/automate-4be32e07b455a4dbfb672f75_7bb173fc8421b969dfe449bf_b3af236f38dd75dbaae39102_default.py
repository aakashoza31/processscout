import sand3d as s3d


def ventilated_cabinet():
    part_c = part_c_body()
    swinging_divider = partition(part_c, "swinging_divider", x=-28.9, y=-30.13, z=69.05)
    hinged_vent_panel = air_vent(part_c, "hinged_vent_panel", x=66.27, y=0.03, z=81.97, rx=-90)
    return s3d.assembly("ventilated_cabinet", part_c, swinging_divider, hinged_vent_panel)


def partition(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    divider = s3d.at(swinging_divider_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", divider, frame, kind="continuous")
    return divider


def air_vent(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    vent = s3d.at(hinged_vent_panel_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", vent, frame, kind="continuous")
    return vent


def part_c_body():
    vent_panel_1 = s3d.transform(vent_panel("vent_panel_1"), x=63.52, y=75.51, z=9.97, rx=0, ry=0, rz=0)
    cabinet_shell_piece = s3d.transform(cabinet_shell("cabinet_shell"), x=-3.52, y=19.91, z=86.55, rx=0, ry=0, rz=0)
    return s3d.group("part_c_body", vent_panel_1, cabinet_shell_piece)


def swinging_divider_body(name):
    piece = s3d.transform(divider_plate(f"{name}_piece"), x=20.55, y=-22.42, z=0, rx=0, ry=0, rz=33.05)
    return s3d.group(name, piece)


def hinged_vent_panel_body(name):
    piece = s3d.transform(vent_panel(f"{name}_piece"), x=-5.45, y=9.76, z=0, rx=0, ry=90, rz=-87.4)
    return s3d.group(name, piece)


def vent_panel(name, width=30, depth=10, height=20):
    panel = s3d.extrude(name, s3d.rect(width, depth), height, both=True)
    opening_width = 12.97 - (-13.3)
    upper_height = 7.22 - 3.53
    lower_height = 0.9 - (-7.69)
    upper_z = (3.53 + 7.22) / 2
    lower_z = (-7.69 + 0.9) / 2
    opening_depth = depth + 2
    upper_tool = s3d.at(
        s3d.extrude("upper_opening", s3d.rect(opening_width, opening_depth), upper_height, both=True),
        x=(12.97 - 13.3) / 2,
        z=upper_z,
    )
    lower_tool = s3d.at(
        s3d.extrude("lower_opening", s3d.rect(opening_width, opening_depth), lower_height, both=True),
        x=(12.97 - 13.3) / 2,
        z=lower_z,
    )
    return s3d.cut(panel, upper_tool, lower_tool)


def divider_plate(name):
    return s3d.extrude(name, s3d.rect(10.0, 60.0), 55.0, both=True)


def cabinet_shell(
    name,
    w=150,
    d=120,
    h=100,
    t=5,
    wall_w=130,
    wall_d=100,
    wall_x=4.78,
    wall_y=-0.05,
    door_w=60,
    door_h=55,
    door_offset=-0.16,
    roof_slope=0.45,
    window_w=30,
    small_window_w=25,
    window_h=15,
    sill=-19.48,
    window_y=20,
    small_window_y=-24,
):
    floor = -h / 2 + t
    left = wall_x - wall_w / 2
    right = wall_x + wall_w / 2
    outline = s3d.poly(
        [
            (left, floor),
            (right, floor),
            (right, h / 2 - roof_slope * right),
            (0, h / 2),
            (left, h / 2 + roof_slope * left),
        ]
    )
    walls = s3d.at(s3d.extrude(name, outline, wall_d, both=True), rx=90, y=wall_y)
    inside = s3d.at(s3d.box("interior", wall_w - 2 * t, wall_d - 2 * t, h), x=wall_x, y=wall_y, z=floor)
    walls = s3d.cut(walls, inside)
    base = s3d.at(s3d.box("plinth", w, d, t), z=-h / 2)
    cabinet = s3d.join(walls, base)
    cabinet = doorway(cabinet, wall_x + door_offset, wall_y - wall_d / 2, floor, door_w, door_h, t)
    cabinet = window_pair(cabinet, left - t, wall_y + window_y, sill, window_w, window_h, wall_w + 2 * t)
    cabinet = window_pair(cabinet, left - t, wall_y + small_window_y, sill, small_window_w, window_h, wall_w + 2 * t)
    return cabinet


def doorway(ob, x, y, bottom, width, height, t):
    frame = s3d.Frame((x, y - t, bottom + height / 2), normal=(0, -1, 0))
    return s3d.pocket(ob, s3d.rect(width, height), depth=3 * t, on=frame)


def window_pair(ob, x, y, bottom, width, height, depth):
    frame = s3d.Frame((x, y, bottom + height / 2), normal=(-1, 0, 0))
    return s3d.pocket(ob, s3d.rect(width, height), depth=depth, on=frame)
