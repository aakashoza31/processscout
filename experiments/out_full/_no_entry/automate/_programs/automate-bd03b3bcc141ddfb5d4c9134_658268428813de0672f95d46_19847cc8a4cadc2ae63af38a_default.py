import math
import sand3d as s3d


def folding_linkage():
    base_frame_group = base_frame_group_body()
    side_link_group = pivoting_link(base_frame_group, "side_link_group", x=-45.05, y=5.8, z=21.4, rx=90)
    guide_rail_group = spinning_group(base_frame_group, "guide_rail_group", x=-45.05, y=-0.1, z=21.4, rx=90, ry=-5.79)
    carriage_group = sliding_group(side_link_group, "carriage_group", x=62.61, y=-0.27, z=5.85, ry=90)
    bracket_group = sliding_group_(guide_rail_group, "bracket_group", x=90.61, y=6.8, z=0.82, rx=-90)
    strap_group = spinning_group_(guide_rail_group, "strap_group", x=33.61, y=4.05, rz=135.88)
    return s3d.assembly(
        "folding_linkage",
        base_frame_group,
        side_link_group,
        guide_rail_group,
        carriage_group,
        bracket_group,
        strap_group,
    )


def pivoting_link(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    side_link_group = s3d.at(side_link_group_body(name), on=frame)
    s3d.joint(f"{name}_spin", side_link_group, frame, kind="continuous")
    return side_link_group


def spinning_group(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    guide_rail_group = s3d.at(guide_rail_group_body(name), on=frame)
    s3d.joint(f"{name}_spin", guide_rail_group, frame, kind="continuous")
    return guide_rail_group


def sliding_group(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage_group = s3d.at(carriage_group_body(name), on=frame)
    s3d.joint(f"{name}_slide", carriage_group, frame, kind="prismatic", range=(-49.2, 27.5))
    return carriage_group


def sliding_group_(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    bracket_group = s3d.at(bracket_group_body(name), on=frame)
    s3d.joint(f"{name}_slide", bracket_group, frame, kind="prismatic", range=(-4.1, 0))
    return bracket_group


def spinning_group_(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    strap_group = s3d.at(strap_group_body(name), on=frame)
    s3d.joint(f"{name}_spin", strap_group, frame, kind="continuous")
    return strap_group


def base_frame_group_body():
    part_e_piece = part_e("base_frame_group_part_e")
    part_e_piece = s3d.transform(part_e_piece, x=-1.08, y=0.05, z=16.93, rx=0, ry=0, rz=0)
    pivot_pin_piece = rod("base_frame_group_pivot_pin", d=2.9, length=12.2)
    pivot_pin_piece = s3d.transform(pivot_pin_piece, x=-45.05, y=-0.1, z=21.4, rx=0, ry=0, rz=90)
    return s3d.group("base_frame_group", part_e_piece, pivot_pin_piece)


def side_link_group_body(name):
    side_link_group_side_link = side_link(f"{name}_side_link")
    side_link_group_side_link = s3d.transform(side_link_group_side_link, x=44.4, y=3.01, z=5.65, rx=90, ry=0, rz=180)
    side_link_group_guide_rod = rod(f"{name}_guide_rod", d=2.24, length=85)
    side_link_group_guide_rod = s3d.transform(side_link_group_guide_rod, x=45.11, y=-0.27, z=5.85, rx=0, ry=0, rz=0)
    side_link_group_extension_spring = extension_spring(f"{name}_extension_spring")
    side_link_group_extension_spring = s3d.transform(
        side_link_group_extension_spring, x=49.16, y=-0.27, z=5.85, rx=-90, ry=0, rz=0
    )
    return s3d.group(name, side_link_group_side_link, side_link_group_guide_rod, side_link_group_extension_spring)


def guide_rail_group_body(name):
    piece = guide_rail(f"{name}_piece")
    piece = s3d.transform(piece, x=44.47, y=3.05, z=0, rx=90, ry=0, rz=0)
    return s3d.group(name, piece)


def carriage_group_body(name):
    piece = sliding_carriage(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=1.66, z=-5.88, rx=0, ry=-90, rz=90)
    return s3d.group(name, piece)


def bracket_group_body(name):
    piece = mounting_bracket(f"{name}_piece")
    piece = s3d.transform(piece, x=-26.96, y=0.7, z=4.55, rx=180, ry=0, rz=180)
    return s3d.group(name, piece)


def strap_group_body(name):
    piece = flexible_strap(f"{name}_piece")
    piece = s3d.transform(piece, x=-21.69, y=0.12, z=-0.27, rx=-90, ry=0, rz=0)
    return s3d.group(name, piece)


def mounting_bracket(
    name,
    w=54.92,
    d=12.25,
    h=16,
    t=0.5,
    tab_width=7.69,
    end_length=2.5,
    rise=11.92,
    slope_run=24.38,
    hole_a=4.3,
    hole_b=4.1,
    hole_x=-19.56,
    hole_pitch=12.91,
    window_width=3.85,
    window_height=11.3,
):
    low = -h / 2
    high = low + t + rise
    end = w / 2 - end_length
    start = end - slope_run
    outline = s3d.poly(
        [
            (-end, low),
            (start, low),
            (end, high - t),
            (w / 2, high - t),
            (w / 2, high),
            (end, high),
            (start, low + t),
            (-end, low + t),
        ]
    )
    plate = s3d.at(s3d.extrude(name, outline, d, both=True), rx=90)
    plate = mounting_holes(plate, hole_a, hole_b, hole_x, hole_pitch, low + t)
    upright = bent_tab(w, h, t, tab_width, end_length)
    upright = window(upright, window_width, window_height, low + 1.5, t)
    return s3d.join(plate, upright)


def mounting_holes(ob, da, db, x, pitch, z):
    s3d.hole(ob, da, on=s3d.Frame((x, 0, z)))
    return s3d.hole(ob, db, on=s3d.Frame((x + pitch, 0, z)))


def bent_tab(w, h, t, width, end_length):
    x = -w / 2
    z = -h / 2
    profile = s3d.poly(
        [
            (x, z + t),
            (x, h / 2),
            (x + t, h / 2),
            (x + t, z + t),
            (x + end_length, z + t),
            (x + end_length, z),
            (x + t, z),
        ]
    )
    return s3d.at(s3d.extrude("bent_tab", profile, width, both=True), rx=90)


def window(ob, width, height, bottom, t):
    shoulder = height - 1.4
    profile = s3d.poly(
        [
            (-width / 2, bottom),
            (width / 2, bottom),
            (width / 2, bottom + shoulder),
            (width / 2 - t, bottom + shoulder),
            (width / 2 - t, bottom + height),
            (-width / 2 + t, bottom + height),
            (-width / 2 + t, bottom + shoulder),
            (-width / 2, bottom + shoulder),
        ]
    )
    return s3d.pocket(ob, profile, on=s3d.bbox(ob, "-X"), depth=t * 2)


def flexible_strap(name, length=44.98, width=12.35, height=3.333, sheet_width=8.2, sheet_t=0.06, roll_d=1.6, tip_d=0.4):
    left = -length / 2
    right = length / 2 - roll_d / 2
    bottom = -height / 2 + sheet_t
    profile = s3d.poly(
        [
            (left + tip_d, height / 2 - tip_d),
            (-20.2, -0.57),
            (-14.2, bottom),
            (16.88, bottom),
            (right, -0.92),
            (right, -0.92 + sheet_t),
            (16.88, bottom + sheet_t),
            (-14.2, bottom + sheet_t),
            (-20.2, -0.57 + sheet_t),
            (left + tip_d, height / 2 - tip_d + sheet_t),
        ]
    )
    strap = s3d.at(s3d.extrude(name, profile, sheet_width, both=True), rx=90, y=-0.31)
    strap = strap_window(strap, -18.55, 5.5, 3.2, height)
    roll = end_roll("roll", roll_d, 10.4, right, -0.27, -0.12)
    tip = s3d.at(s3d.extrude("tip", s3d.rect(0.76, width, r=tip_d / 2), 0.76), x=left + 0.76 / 2, z=height / 2 - 0.76)
    return s3d.join(strap, roll, tip)


def end_roll(name, diameter, span, x, y, z):
    return s3d.at(s3d.extrude(name, s3d.circle(diameter), span, both=True), rx=90, x=x, y=y, z=z)


def strap_window(ob, x, length, width, depth):
    return s3d.pocket(ob, s3d.rect(length, width), depth=depth * 2, on=s3d.Frame((x, -0.31, depth / 2)))


def side_link(name, length=95.71, width=11.3, height=11.65, sheet=0.5, floor_t=1, end_radius=3.2):
    low = -height / 2
    wall = side_plate("side", length, height, sheet, end_radius)
    wall = s3d.at(wall, y=-(width - sheet) / 2)
    other = s3d.transform(s3d.copy(wall), mirror="y")
    floor = s3d.at(s3d.extrude(name, s3d.rect(length - end_radius, width), floor_t), x=-end_radius / 2, z=low)
    floor = floor_bores(floor, 7.02, 3.94)
    cap = s3d.at(
        s3d.extrude("return", s3d.rect(sheet, (width - 1.5) / 2), height),
        x=-(length - sheet) / 2,
        y=(width + 1.5) / 4,
        z=low,
    )
    cap_other = s3d.transform(s3d.copy(cap), mirror="y")
    return s3d.join(floor, wall, other, cap, cap_other)


def side_plate(name, length, height, sheet, radius):
    low = -height / 2
    end_x = length / 2 - radius
    end_z = low + radius
    outline = s3d.poly(
        [
            (-length / 2, low),
            (end_x, low),
            s3d.arc(center=(end_x, end_z), r=radius, start=-90, end=90),
            (26, 2.25),
            (-20.5, 2.25),
            (-25, height / 2),
            (-length / 2, height / 2),
        ]
    )
    plate = s3d.extrude(name, outline, sheet, both=True)
    plate = s3d.hole(plate, 3.6, on=(-44.15, -1.63))
    plate = s3d.hole(plate, 3.2, on=(end_x, end_z))
    plate = s3d.hole(plate, 2.5, on=(-41.65, 2.95))
    plate = s3d.pocket(plate, s3d.rect(42.3, 1.2), on=s3d.Frame((-20.5, -1.03, 0)))
    return s3d.at(plate, rx=90)


def floor_bores(ob, large, small):
    ob = s3d.hole(ob, large, on=s3d.grid(2, 1, 83.96, on=s3d.Frame((-0.73, 0.25, 0))))
    return s3d.hole(ob, small, on=s3d.grid(2, 1, 59.9, on=s3d.Frame((-0.73, 0.25, 0))))


def guide_rail(
    name, length=95.79, width=8.2, height=7.51, thickness=0.25, floor_length=80.37, floor_center=4.21, wall_height=5.25
):
    bottom = -height / 2
    end = floor_center + floor_length / 2
    start = floor_center - floor_length / 2
    floor = s3d.at(s3d.extrude(name, s3d.rect(floor_length, width), thickness), x=floor_center, z=bottom)
    wall = rail_wall(length, width, height, thickness, wall_height, start, end)
    twin = s3d.transform(s3d.copy(wall), mirror="y")
    floor = s3d.join(floor, wall, twin)
    tongue = s3d.at(
        s3d.extrude("tongue", s3d.rect(length / 2 - end, 1.8), thickness), x=(end + length / 2) / 2, z=bottom
    )
    return s3d.join(floor, tongue)


def rail_wall(length, width, height, thickness, wall_height, start, end):
    low = -height / 2
    high = low + wall_height
    outline = s3d.poly(
        [
            (-length / 2, height / 2),
            (-length / 2, height / 2 - 2.8),
            (start, low),
            (end, low),
            (end + 1, high),
            (-31.5, high),
            (-39.5, height / 2),
        ]
    )
    wall = s3d.at(s3d.extrude("wall", outline, thickness), rx=90, y=-width / 2 + thickness)
    return wall_details(wall, width, thickness, height, high, low)


def wall_details(wall, width, thickness, height, high, low):
    wall = s3d.hole(wall, 1.7, on=s3d.Frame((-11, -width / 2, -1), normal=(0, -1, 0)))
    wall = s3d.hole(wall, 1.7, on=s3d.Frame((42.5, -width / 2, -0.5), normal=(0, -1, 0)))
    wall = s3d.hole(wall, 3.5, on=s3d.Frame((-45, -width / 2, height / 2), normal=(0, -1, 0)))
    wall = s3d.pocket(
        wall,
        s3d.rect(6, 3.25),
        depth=thickness * 2,
        on=s3d.Frame((10.5, -width / 2, low + 3.25 / 2), normal=(0, -1, 0), up=(0, 0, 1)),
    )
    return s3d.pocket(
        wall,
        s3d.rect(5.7, 2),
        depth=thickness * 2,
        on=s3d.Frame((31, -width / 2, high - 0.5), normal=(0, -1, 0), up=(0, 0, 1)),
    )


def part_e(name, length=98.01, width=12.5, height=19, thickness=0.5, bend_d=19.5, bend_x=-6.34):
    t = thickness
    bottom = -height / 2
    cz = height / 2 - 5.25
    r = bend_d / 2
    start = math.degrees(math.asin((height / 2 - cz) / r))
    profile = s3d.poly(
        [
            (-length / 2 + 5, height / 2),
            (bend_x - r * math.cos(math.radians(start)), height / 2),
            s3d.arc(center=(bend_x, cz), r=r, start=180 - start, end=270),
            (38.5, -6.91),
            (40.5, bottom),
            (-33.5, bottom),
            (-35, -2),
            (-44, -0.5),
            s3d.arc(center=(-44, 4.5), r=5, start=270, end=90),
        ]
    )
    side = s3d.at(s3d.extrude("side", profile, t, both=True), rx=90, y=width / 2 - t / 2)
    side = side_holes(side, width / 2, -44, -23.3, 3, 6, 4)
    twin = s3d.transform(s3d.copy(side), mirror="y")
    floor = s3d.at(s3d.extrude(name, s3d.rect(74, width), t), x=3.5, z=bottom)
    floor = floor_holes(floor, 3, 54.5, 5.25)
    tab = s3d.extrude(
        "tab",
        s3d.poly(
            [(40.5, bottom), (43, -7.11), (length / 2, -7.11), (length / 2, -6.61), (43, -6.61), (40.5, bottom + t)]
        ),
        width,
        both=True,
    )
    tab = s3d.at(tab, rx=90)
    return s3d.join(floor, side, twin, tab)


def side_holes(ob, outer_y, round_x, square_x, diameter, square_w, square_h):
    ob = s3d.hole(ob, diameter, on=s3d.Frame((round_x, outer_y, 4.5), normal=(0, 1, 0)))
    ob = s3d.pocket(
        ob, s3d.rect(square_w, square_h), depth=outer_y, on=s3d.Frame((square_x, outer_y, 1.5), normal=(0, 1, 0))
    )
    return s3d.pocket(
        ob,
        s3d.rect(square_w / 2, square_h / 2),
        depth=outer_y,
        on=s3d.Frame((square_x + 1, outer_y, -9), normal=(0, 1, 0)),
    )


def floor_holes(ob, diameter, pitch, center):
    return s3d.hole(ob, diameter, on=s3d.grid(2, 1, pitch).move(x=center))


def rod(name, d, length):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True), ry=90)


def extension_spring(name, length=92.11, diameter=3.1, pitch=1.08, wire_d=0.0962):
    path = s3d.helix(diameter - wire_d, pitch, length)
    spring = s3d.wire(name, path, wire_d)
    return s3d.at(spring, ry=90, x=-length / 2)


def sliding_carriage(
    name,
    length=21.95,
    width=9.57,
    height=6.35,
    channel=5.4,
    shelf_bottom=-1.03,
    shelf_top=-0.18,
    bridge_start=4.23,
    bridge_end=5.88,
    key_start=-6.93,
    key_end=-4.27,
    key_width=2.15,
    arch_d=2.24,
    arch_z=1.66,
    trough_d=6,
    trough_z=2.63,
):
    wall = (width - channel) / 2
    rail_h = height / 2 - shelf_bottom
    rail = s3d.at(s3d.extrude(name, s3d.rect(length, wall), rail_h), y=-(width - wall) / 2, z=shelf_bottom)
    other = s3d.transform(s3d.copy(rail), mirror="y")
    shelf = s3d.at(
        s3d.extrude("shelf", s3d.rect(bridge_start + length / 2, channel), shelf_top - shelf_bottom),
        x=(bridge_start - length / 2) / 2,
        z=shelf_bottom,
    )
    bridge = s3d.at(
        s3d.extrude("bridge", s3d.rect(bridge_end - bridge_start, channel), rail_h),
        x=(bridge_start + bridge_end) / 2,
        z=shelf_bottom,
    )
    bridge = arch_opening(bridge, arch_d, arch_z, key_width, shelf_bottom, bridge_end)
    key = s3d.at(
        s3d.extrude("key", s3d.rect(key_end - key_start, key_width), shelf_bottom + height / 2),
        x=(key_start + key_end) / 2,
        z=-height / 2,
    )
    result = s3d.join(rail, other, shelf, bridge, key)
    return trough(result, trough_d, trough_z, bridge_start + length / 2, -length / 2)


def arch_opening(ob, diameter, center_z, opening_width, bottom, end):
    face = s3d.Frame((end, 0, center_z), normal=(1, 0, 0))
    ob = s3d.hole(ob, diameter, on=face)
    opening_frame = s3d.Frame((end, 0, (center_z + bottom) / 2), normal=(1, 0, 0))
    return s3d.pocket(ob, s3d.rect(opening_width, center_z - bottom), on=opening_frame)


def trough(ob, diameter, center_z, length, start):
    frame = s3d.Frame((start, 0, center_z), normal=(-1, 0, 0))
    return s3d.hole(ob, diameter, depth=length, on=frame)
