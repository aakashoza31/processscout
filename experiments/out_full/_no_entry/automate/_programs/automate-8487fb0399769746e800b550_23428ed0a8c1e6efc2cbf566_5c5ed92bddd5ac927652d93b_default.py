import sand3d as s3d


def sliding_gate():
    part_a = part_a_body()
    moving_carriage = carriage(part_a, "moving_carriage", x=650.07, y=-329.97, z=2500, rx=90, ry=88.4, rz=90)
    return s3d.assembly("sliding_gate", part_a, moving_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    frame_2 = frame.move(z=309.63).turn(rx=-90, ry=-88.4, rz=88.4)
    moving_carriage = s3d.at(moving_carriage_body(f"{name}"), on=frame_2)
    s3d.joint(f"{name}_slide", moving_carriage, frame, kind="prismatic", range=(-1300.2, 0))
    s3d.joint(f"{name}_spin", moving_carriage, s3d.local(parent, 959.7, -329.97, 2500, 0, 0, 1.6), kind="continuous")
    return moving_carriage


def part_a_body():
    part_a_piece = part_a("part_a_piece")
    mounting_bracket_1 = s3d.transform(block("mounting_bracket_1", 18, 500, 800), x=71.7, y=-321.3, z=400, rz=90)
    mounting_bracket_2 = s3d.transform(block("mounting_bracket_2", 18, 500, 800), x=-428.3, y=-325.3, z=400, rz=90)
    part_a_piece = s3d.transform(part_a_piece, x=-0.3, y=17.7, z=1250)
    return s3d.group("part_a_body", part_a_piece, mounting_bracket_1, mounting_bracket_2)


def moving_carriage_body(name):
    piece = s3d.transform(block(f"{name}_piece", 620, 18, 2500), x=-309.51, y=8.67, z=-1250)
    return s3d.group(name, piece)


def part_a(
    name,
    w=1920,
    d=660,
    h=2500,
    t=18,
    opening=1000,
    shift=-160,
    shelf_z=-450,
    drop=100,
    recess_w=500,
    recess_d=400,
    recess_y=-30,
    back_gap=4,
):
    back_y = d / 2 - t / 2
    back = s3d.at(s3d.extrude(name, s3d.rect(w, t), h, both=True), y=back_y)
    side = s3d.at(s3d.extrude("side", s3d.rect(t, d), h, both=True), x=-w / 2 + t / 2)
    other = s3d.transform(s3d.copy(side), mirror="x")
    bottom = s3d.at(s3d.extrude("bottom", s3d.rect(w, d), t), z=-h / 2)
    inner_depth = d - t - back_gap
    inner_back = s3d.at(
        s3d.extrude("inner_back", s3d.rect(opening + 2 * t, t), h / 2 - shelf_z),
        x=shift,
        y=d / 2 - t - back_gap - t / 2,
        z=shelf_z,
    )
    wall = s3d.extrude("inner_wall", s3d.rect(t, inner_depth), h / 2 - shelf_z)
    walls = s3d.at(wall, on=s3d.grid(2, 1, opening + t), x=shift, y=-(t + back_gap) / 2, z=shelf_z)
    left_width = w / 2 + shift - opening / 2
    right_width = w / 2 - shift - opening / 2
    left_cap = s3d.at(s3d.extrude("left_cap", s3d.rect(left_width, d), t), x=-w / 2 + left_width / 2, z=h / 2 - t)
    right_cap = s3d.at(s3d.extrude("right_cap", s3d.rect(right_width, d), t), x=w / 2 - right_width / 2, z=h / 2 - t)
    tray = recessed_shelf(opening + 2 * t, inner_depth, t, shelf_z, drop, recess_w, recess_d, shift, recess_y)
    return s3d.join(back, side, other, bottom, inner_back, walls, left_cap, right_cap, tray)


def recessed_shelf(w, d, t, z, drop, rw, rd, x, y):
    slab = s3d.at(s3d.extrude("shelf", s3d.rect(w, d), t), x=x, y=-(660 - d) / 2, z=z - t)
    slab = s3d.pocket(slab, s3d.rect(rw, rd), on=s3d.Frame((x, y, z)), depth=t)
    pan = s3d.box("recess", rw + 2 * t, rd + 2 * t, drop)
    pan = s3d.shell(pan, t, open="top")
    pan = s3d.at(pan, x=x, y=y, z=z - drop)
    return s3d.join(slab, pan)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)
