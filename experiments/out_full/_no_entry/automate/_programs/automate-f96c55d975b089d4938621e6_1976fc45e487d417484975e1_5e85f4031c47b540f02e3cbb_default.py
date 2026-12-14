import math
import sand3d as s3d


def lectern():
    lectern_stand = lectern_stand_body()
    swivel_display = display(lectern_stand, "swivel_display", x=-0.05, y=-8.94, z=1342.72, rx=0.27)
    return s3d.assembly("lectern", lectern_stand, swivel_display)


def display(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    swivel_display = s3d.at(swivel_display_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", swivel_display, frame, kind="continuous")
    return swivel_display


def lectern_stand_body():
    support_leg_1 = s3d.transform(block("support_leg_1_piece"), x=-463.4, y=399.88, z=384.64)
    support_leg_2 = s3d.transform(block("support_leg_2_piece"), x=-463.4, y=-387.52, z=384.64)
    lectern_housing_piece = s3d.transform(
        lectern_housing("lectern_housing_piece"), x=-0.05, y=6.33, z=1076.09, rx=90.27
    )
    shelf_panel_1 = s3d.transform(block("shelf_panel_1_piece", 1016, 825.5, 12.7), x=0.15, y=6.18, z=775.64)
    support_leg_3 = s3d.transform(block("support_leg_3_piece"), x=463.7, y=399.88, z=384.64)
    support_grille_piece = s3d.transform(support_grille("support_grille_piece"), x=0.15, y=6.18, z=801.04)
    shelf_panel_2 = s3d.transform(block("shelf_panel_2_piece", 1016, 825.5, 12.7), x=0.15, y=6.18, z=826.44)
    support_leg_4 = s3d.transform(block("support_leg_4_piece"), x=463.7, y=-387.52, z=384.64)
    return s3d.group(
        "lectern_stand",
        support_leg_1,
        support_leg_2,
        lectern_housing_piece,
        shelf_panel_1,
        support_leg_3,
        support_grille_piece,
        shelf_panel_2,
        support_leg_4,
    )


def swivel_display_body(name, bezel_y=-211.72, panel_y=-209.47, panel_z=257.49, panel_rx=-34.74):
    bezel = s3d.transform(display_bezel(f"{name}_display_bezel"), y=bezel_y, z=201.59)
    panel = s3d.transform(block(f"{name}_display_panel", 914, 457.2, 6.25), y=panel_y, z=panel_z, rx=panel_rx)
    return s3d.group(name, bezel, panel)


def block(name, sx=88.9, sy=38.1, sz=769.3):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def display_bezel(
    name,
    w=1041.4,
    d=423.45,
    h=403.18,
    t=12.5,
    lip=30,
    angle=35,
    opening_w=818.6,
    opening_l=400,
    corner=35,
    opening_offset=22,
    hole_d=5,
    hole_span=850,
    row_span=440,
):
    a = math.radians(angle)
    y0 = -d / 2 + lip
    z0 = h / 2
    length = (d - lip) / math.cos(a)
    z1 = z0 - length * math.sin(a)
    cy = (y0 + d / 2) / 2
    cz = (z0 + z1) / 2
    plate = s3d.extrude(name, s3d.rect(w, length), t)
    plate = s3d.at(plate, rx=-angle, y=cy - t * math.sin(a), z=cz - t * math.cos(a))
    mounting = plate.face("top").move(y=opening_offset)
    plate = s3d.pocket(plate, s3d.rect(opening_w, opening_l, r=corner), on=mounting)
    plate = fasteners(plate, mounting, hole_d, hole_span, row_span, opening_l)
    side = side_return(w, d, h, t, lip, z1, a)
    other = s3d.transform(s3d.copy(side), mirror="x")
    back = s3d.at(s3d.box("back_lip", w, lip, t), y=-d / 2 + lip / 2, z=h / 2 - t)
    front = s3d.at(s3d.box("front_return", w, t, z1 + h / 2), y=d / 2 - t / 2, z=-h / 2)
    return s3d.join(plate, side, other, back, front)


def side_return(w, d, h, t, lip, z1, a):
    outline = s3d.poly(
        [(-d / 2, h / 2), (-d / 2 + lip, h / 2), (d / 2, z1), (d / 2, -h / 2), (-d / 2, -h / 2 + (d - t) * math.tan(a))]
    )
    frame = s3d.Frame((w / 2 - t, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
    return s3d.extrude("side", outline, t, on=frame)


def fasteners(ob, frame, diameter, span, rows, opening_l):
    ob = s3d.hole(ob, diameter, on=s3d.grid(7, 2, span / 6, rows, on=frame))
    return s3d.hole(ob, diameter, on=s3d.grid(2, 3, span, opening_l / 4, on=frame))


def lectern_housing(
    name,
    width=1041.4,
    depth=533.39,
    height=853.32,
    thickness=12.5,
    rail_depth=63.5,
    slope_start=106.68,
    front_height=444.5,
):
    t = thickness
    low = -height / 2
    high = height / 2
    back = -depth / 2
    front = depth / 2
    shoulder = back + rail_depth
    top_front = low + front_height
    side_profile = s3d.poly(
        [
            (-low, back),
            (-low, front),
            (-top_front, front),
            (-(high - slope_start), shoulder),
            (-high, shoulder),
            (-high, back),
        ]
    )
    side = s3d.at(s3d.extrude(name, side_profile, t, both=True), ry=90, x=(width - t) / 2)
    twin = s3d.transform(s3d.copy(side), mirror="x")
    bottom = s3d.at(s3d.extrude("bottom", s3d.rect(width, depth), t), z=low)
    wall = s3d.at(s3d.extrude("front wall", s3d.rect(width, t), front_height), y=front - t / 2, z=low)
    rail = s3d.at(s3d.extrude("rail", s3d.rect(width, rail_depth), t), y=back + rail_depth / 2, z=high - t)
    return s3d.join(side, twin, bottom, wall, rail)


def support_grille(name, w=1016, d=825.5, h=38.1):
    rib = 9.5
    edge = 12.4
    nx = 9
    ny = 7
    px = (w - 2 * edge - rib) / nx
    py = (d - 2 * edge - rib) / ny
    clear_x = px - rib
    clear_y = py - rib
    grille = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    openings = s3d.at(s3d.extrude("opening", s3d.rect(clear_x, clear_y), h + 2, both=True), on=s3d.grid(nx, ny, px, py))
    s3d.cut(grille, openings)
    return grille
