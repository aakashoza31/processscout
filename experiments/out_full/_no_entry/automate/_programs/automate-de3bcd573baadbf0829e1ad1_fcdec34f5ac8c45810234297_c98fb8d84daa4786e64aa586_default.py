import sand3d as s3d


def display_cabinet():
    part_a = part_a_body()
    left_door = sliding_spinning_door(part_a, "left_door", x=-311.1, y=649.31, z=428.66)
    center_door = sliding_spinning_door_(part_a, "center_door", x=-260.3, y=-925.49, z=428.66)
    right_door = sliding_spinning_door__(part_a, "right_door", x=-311.1, y=115.91, z=428.66)
    return s3d.assembly("display_cabinet", part_a, left_door, center_door, right_door)


def sliding_spinning_door(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    left_door = s3d.at(left_door_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", left_door, frame, kind="prismatic", range=(-25.4, 50.8))
    s3d.joint(f"{name}_spin", left_door, frame, kind="continuous")
    return left_door


def sliding_spinning_door_(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    center_door = s3d.at(center_door_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", center_door, frame, kind="prismatic", range=(-25.4, 50.8))
    s3d.joint(f"{name}_spin", center_door, frame, kind="continuous")
    return center_door


def sliding_spinning_door__(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    right_door = s3d.at(right_door_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", right_door, frame, kind="prismatic", range=(-25.4, 50.8))
    s3d.joint(f"{name}_spin", right_door, frame, kind="continuous")
    return right_door


def part_a_body():
    part = s3d.transform(part_a("part_a"), x=0.05, y=0.02, z=454.06, rz=90)
    return s3d.group("part_a_body", part)


def left_door_body(name):
    pane = s3d.transform(block(f"{name}_side_glass_pane", 431.8, 25.4, 781.05), x=12.7, y=-241.3, z=12.7, rz=90)
    frame = s3d.transform(door(f"{name}_door"), x=25.4, y=-241.3, z=12.7, rz=90)
    return s3d.group(name, pane, frame)


def center_door_body(name):
    pane = s3d.transform(block(f"{name}_center_glass_pane", 457.2, 25.4, 781.05), x=-38.1, y=254, z=12.7, rz=90)
    frame = s3d.transform(door_b(f"{name}_door_b"), x=-25.4, y=254, z=12.7, rz=90)
    return s3d.group(name, pane, frame)


def right_door_body(name):
    pane = s3d.transform(block(f"{name}_side_glass_pane", 431.8, 25.4, 781.05), x=12.7, y=-241.3, z=12.7, rz=90)
    frame = s3d.transform(door_c(f"{name}_door_c"), x=25.4, y=-241.3, z=12.7, rz=90)
    return s3d.group(name, pane, frame)


def block(name, sx=431.8, sy=25.4, sz=781.05):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def door(name, width=482.6, depth=50.8, height=831.85):
    rail = (height - 50.8) / 2
    stile = (width - 50.8) / 2
    frame = s3d.extrude(name, s3d.rect(width, depth), height, both=True)
    opening = s3d.extrude("opening", s3d.rect(width - 50.8, depth + 2), height - 50.8, both=True)
    opening = s3d.at(opening, z=0)
    return s3d.cut(frame, opening)


def part_a(name, w=1851.03, d=622.3, h=908.05, t=50.8, stile_w=101.6, end_w=304.8, first_x=-417.515, stile_pitch=558.8):
    half_t = t / 2
    top = s3d.at(s3d.extrude(name, s3d.rect(w, d), t), z=h / 2 - t)
    inset_top = panel("under_top", w, d - t, half_t, 0, -half_t, h / 2 - t - half_t / 2)
    floor = panel("floor", w, d - t, t, 0, -half_t, -h / 2 + t / 2)
    wall_h = h - 2 * t
    back = panel("back", w, t, wall_h, 0, -d / 2 + t / 2, 0)
    left = panel("left", half_t, d - t, wall_h, -w / 2 + half_t / 2, -half_t, 0)
    end = panel("end", end_w, d - t, wall_h, w / 2 - end_w / 2, -half_t, 0)
    lip = panel("end_lip", end_w - half_t, t, wall_h, w / 2 - (end_w - half_t) / 2, d / 2 - t / 2, 0)
    stiles = s3d.at(
        s3d.extrude("stile", s3d.rect(stile_w, half_t), wall_h, both=True),
        on=s3d.grid(2, 1, stile_pitch),
        x=first_x + stile_pitch / 2,
        y=d / 2 - t - half_t / 2,
    )
    rib = panel("rib", half_t, t, wall_h, first_x + stile_pitch - half_t / 2, d / 2 - t / 2, 0)
    return s3d.join(top, inset_top, floor, back, left, end, lip, stiles, rib)


def panel(name, w, d, h, x, y, z):
    return s3d.at(s3d.extrude(name, s3d.rect(w, d), h, both=True), x=x, y=y, z=z)


def door_b(name, w=508, d=50.8, h=831.85):
    rail = d / 2
    side_h = h - 2 * rail
    top_z = (h - rail) / 2
    side_x = (w - rail) / 2
    frame = s3d.at(s3d.extrude(name, s3d.rect(w, d), rail, both=True), z=top_z)
    bottom = s3d.at(s3d.extrude("rail", s3d.rect(w, d), rail, both=True), z=-top_z)
    left = s3d.at(s3d.extrude("stile", s3d.rect(rail, d), side_h, both=True), x=-side_x)
    right = s3d.at(s3d.extrude("stile", s3d.rect(rail, d), side_h, both=True), x=side_x)
    s3d.join(frame, bottom, left, right)
    return frame


def door_c(name, w=482.6, d=50.8, h=831.85):
    frame = s3d.extrude(name, s3d.rect(w, h), d, both=True)
    frame = s3d.at(frame, rx=90)
    opening = s3d.extrude("opening", s3d.rect(w - d, h - d), d + 2, both=True)
    opening = s3d.at(opening, rx=90)
    return s3d.cut(frame, opening)
