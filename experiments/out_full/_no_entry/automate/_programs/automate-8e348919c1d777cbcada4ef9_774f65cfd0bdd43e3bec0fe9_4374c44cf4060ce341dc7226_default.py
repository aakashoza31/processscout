import math
import sand3d as s3d


def recoil_mechanism():
    main_housing = main_housing_body()
    sliding_barrel_carriage = carriage(main_housing, "sliding_barrel_carriage", x=45.43, y=7.72, z=16.23, ry=90)
    plunger_carriage = plunger(main_housing, "plunger_carriage", x=19.36, y=7.72, z=16.23, ry=-90)
    return s3d.assembly("recoil_mechanism", main_housing, sliding_barrel_carriage, plunger_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    barrel = s3d.at(sliding_barrel_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", barrel, frame, kind="prismatic", range=(0, 19))
    return barrel


def plunger(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_plunger = s3d.at(plunger_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", sliding_plunger, frame, kind="prismatic", range=(-45.5, 60.5))
    return sliding_plunger


def main_housing_body():
    washer = s3d.transform(part_1_8_in_fender_washer("part_1_8_in_fender_washer_piece"), x=46.64, y=7.72, z=16.23)
    pin = s3d.transform(dowel_pin("dowel_pin_piece"), x=49.83, y=14.95, z=9.66)
    guide = s3d.transform(hollow_guide_rod("hollow_guide_rod_piece"), x=-9.57, y=7.72, z=16.23)
    reinforcement = s3d.transform(housing_reinforcement("housing_reinforcement_piece"), x=-20.17, y=-2.08, z=16.23)
    housing = s3d.transform(recoil_housing("recoil_housing_piece"), x=9.83, y=-2.08, z=16.23)
    pin_b = s3d.transform(dowel_pin_b("dowel_pin_b_piece"), x=49.83, y=14.95, z=22.79)
    bracket = s3d.transform(end_bracket("end_bracket_piece"), x=33.94, y=0.92, z=16.23)
    return s3d.group("main_housing", washer, pin, guide, reinforcement, housing, pin_b, bracket)


def sliding_barrel_carriage_body(name):
    piece = s3d.transform(barrel(f"{name}_piece"), y=-5.78, z=-55, ry=-90)
    return s3d.group(name, piece)


def plunger_carriage_body(name):
    piece = s3d.transform(sliding_plunger(f"{name}_piece"), z=11.7, ry=90)
    return s3d.group(name, piece)


def part_1_8_in_fender_washer(name):
    return tube(name, d=19.05, length=1.59, bore=3.17)


def dowel_pin(name):
    return rod(name, d=3, length=30)


def hollow_guide_rod(name):
    return tube(name, d=8.1, length=110, bore=6.1)


def dowel_pin_b(name):
    return rod(name, d=3, length=30)


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob, ry=90)


def rod(name, d, length):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True), ry=90)


def barrel(
    name,
    length=110,
    height=19.7,
    shaft_d=12.3,
    bore_d=8.3,
    axis_y=5.78,
    head_length=15,
    wall=2,
    back_y=-21.67,
    sleeve_d=13.7,
    sleeve_length=16.32,
):
    tube_part = s3d.at(s3d.extrude(name, s3d.circle(shaft_d), length - wall, both=True), ry=90, x=-wall / 2, y=axis_y)
    head_width = axis_y - back_y
    head = s3d.at(
        s3d.extrude("head", s3d.rect(head_length, head_width), height, both=True),
        x=(length - head_length) / 2,
        y=(axis_y + back_y) / 2,
    )
    channel(head, length, head_length, head_width, height, wall, axis_y, back_y)
    sleeve = s3d.at(
        s3d.extrude("sleeve", s3d.circle(sleeve_d), sleeve_length, both=True),
        ry=90,
        x=(length - sleeve_length) / 2,
        y=axis_y,
    )
    s3d.join(tube_part, head, sleeve)
    s3d.hole(tube_part, bore_d, on=s3d.Frame((length / 2, axis_y, 0), normal=(1, 0, 0)))
    return tube_part


def channel(ob, length, head_length, width, height, wall, axis_y, back_y):
    cavity = s3d.at(
        s3d.extrude("channel", s3d.rect(head_length, width - wall * 2.5), height - wall * 2, both=True),
        x=(length - head_length) / 2 - wall,
        y=(axis_y + back_y + wall * 2.5) / 2,
    )
    s3d.cut(ob, cavity)
    notch = s3d.at(
        s3d.extrude("notch", s3d.rect(head_length + wall, wall * 2), height / 2, both=True),
        x=(length - head_length) / 2,
        y=back_y + wall / 2,
    )
    s3d.cut(ob, notch)


def housing_reinforcement(
    name, width=43.6, height=28, depth=10, wall=1.9, radius=6, key_width=4, key_depth=3, key_y=13.7, key_angle=10
):
    outer = s3d.extrude(name, s3d.rect(width, height, r=radius), depth, both=True)
    inner = s3d.extrude("opening", s3d.rect(width - 2 * wall, height - 2 * wall, r=4), depth + 2, both=True)
    frame = s3d.cut(outer, inner)
    upper = reinforcement_key(key_width, key_depth, key_angle, depth)
    upper = s3d.at(upper, x=key_y, y=height / 2 - wall - key_depth / 2)
    lower = s3d.transform(s3d.copy(upper), mirror="y")
    side = reinforcement_key(key_width, key_depth, key_angle, depth)
    side = s3d.at(side, rz=90, x=-width / 2 + wall + key_depth / 2)
    frame = s3d.join(frame, upper, lower, side)
    return s3d.at(frame, rx=90, rz=90)


def reinforcement_key(width, reach, angle, depth):
    narrow = width - 2 * reach * math.tan(math.radians(angle))
    outline = s3d.poly(
        [(-width / 2, -reach / 2), (width / 2, -reach / 2), (narrow / 2, reach / 2), (-narrow / 2, reach / 2)]
    )
    return s3d.extrude("key", outline, depth, both=True)


def recoil_housing(
    name,
    length=70,
    width=39.6,
    height=24,
    wall=2,
    corner=4,
    bore=14,
    bore_y=9.8,
    groove_y=13.7,
    groove_width=4,
    groove_depth=3,
    lip=3,
    fixing_d=3,
    fixing_y=17.03,
    fixing_z=6.56,
    fixing_depth=10,
    window_length=22,
    window_height=8,
):
    frame = s3d.Frame((-length / 2, 0, 0), normal=(1, 0, 0))
    body = s3d.extrude(name, s3d.rect(width, height, r=corner), length, on=frame)
    cavity_profile = housing_cavity(width, height, wall, corner, bore, bore_y, lip)
    tool = s3d.extrude("interior", cavity_profile, length - wall, on=frame.offset(wall))
    body = s3d.cut(body, tool)
    body = guide_grooves(body, length, width, height, groove_y, groove_width, groove_depth, wall)
    body = end_openings(body, length, wall, bore, bore_y, fixing_d, fixing_y, fixing_z, fixing_depth)
    return side_window(body, width, bore, window_length, window_height, wall)


def housing_cavity(width, height, wall, corner, bore, bore_y, lip):
    left = -width / 2 + wall
    top = height / 2 - wall
    radius = bore / 2
    return s3d.poly(
        [
            (left, -top + wall),
            s3d.arc(center=(left + wall, -top + wall), r=wall, start=180, end=270),
            (bore_y, -top),
            (bore_y - 0.4, -radius),
            s3d.arc(center=(bore_y, 0), r=radius, start=270, end=450),
            (bore_y - 0.4, radius),
            (bore_y, top),
            (left + wall, top),
            s3d.arc(center=(left + wall, top - wall), r=wall, start=90, end=180),
            (left, corner),
            (left + lip, corner + 0.4),
            (left + lip, -corner - 0.4),
            (left, -corner),
        ]
    )


def guide_grooves(body, length, width, height, position, width_g, depth, wall):
    top = height / 2
    half = width_g / 2
    profile = s3d.poly(
        [
            (position - half + 0.3, top),
            (position + half - 0.3, top),
            (position + half, top - depth),
            (position - half, top - depth),
        ]
    )
    tool = s3d.extrude("upper_guide", profile, length, on=s3d.Frame((-length / 2, 0, 0), normal=(1, 0, 0)))
    lower = s3d.transform(s3d.copy(tool), mirror="z")
    body = s3d.cut(body, tool, lower)
    side = s3d.poly(
        [
            (-width / 2, -wall),
            (-width / 2 + wall + 1, -wall - 0.5),
            (-width / 2 + wall + 1, wall + 0.5),
            (-width / 2, wall),
        ]
    )
    tool = s3d.extrude("side_guide", side, length, on=s3d.Frame((-length / 2, 0, 0), normal=(1, 0, 0)))
    return s3d.cut(body, tool)


def end_openings(body, length, wall, bore, bore_y, diameter, y, z, depth):
    body = s3d.hole(body, bore - 0.9, on=s3d.Frame((-length / 2, bore_y, 0), normal=(-1, 0, 0)), depth=wall)
    frames = s3d.grid(1, 2, 0, 2 * z, on=s3d.Frame((length / 2, y, 0), normal=(1, 0, 0)))
    return s3d.hole(body, diameter, on=frames, depth=depth)


def side_window(body, width, bore, length, height, wall):
    frame = s3d.Frame((bore, width / 2, -wall / 2), normal=(0, 1, 0))
    return s3d.pocket(body, s3d.rect(length, height), depth=height, on=frame)


def sliding_plunger(name, length=23.39, shaft_d=5.69, collar_d=6.91):
    half = length / 2
    radius = shaft_d / 2
    collar_radius = collar_d / 2
    collar_length = 0.51
    shaft_length = 18.12
    shaft_center = 1.62
    shoulder = half - collar_length
    shaft_start = shaft_center - shaft_length / 2
    profile = [
        (0, -half),
        (radius * 0.64, -half),
        (radius * 0.78, -half + 0.8),
        (radius * 0.91, -half + 1.8),
        (radius, shaft_start),
        (radius, shoulder),
        (collar_radius, shoulder),
        (collar_radius, half),
        (0, half),
    ]
    return s3d.at(s3d.revolve(name, profile), ry=90)


def end_bracket(
    name, width=21.76, depth=37.6, height=28, wall=1.9, radius=6, web_width=10, notch_y=0.65, lip=3, tail_width=9.75
):
    y = depth / 2 - radius
    z = height / 2 - radius
    xmin = width / 2 - web_width
    inner = radius - wall
    outline = s3d.poly(
        [
            (-depth / 2, -height / 2),
            (y, -height / 2),
            s3d.arc(center=(y, -z), r=radius, start=-90, end=0),
            (depth / 2, z),
            s3d.arc(center=(y, z), r=radius, start=0, end=90),
            (-depth / 2, height / 2),
            (-depth / 2, height / 2 - wall),
            (y, height / 2 - wall),
            s3d.arc(center=(y, z), r=inner, start=90, end=0),
            (depth / 2 - wall, -z),
            s3d.arc(center=(y, -z), r=inner, start=0, end=-90),
            (-depth / 2, -height / 2 + wall),
        ]
    )
    ob = s3d.at(s3d.extrude(name, outline, width, both=True), rx=90, rz=90)
    slope = (width - web_width) / depth
    tip_right = -width / 2 + tail_width
    step_right = tip_right + (notch_y + depth / 2) * slope
    plan = s3d.poly(
        [
            (-width / 2, -depth / 2),
            (tip_right, -depth / 2),
            (step_right, notch_y),
            (width / 2, notch_y),
            (width / 2, depth / 2),
            (xmin, depth / 2),
        ]
    )
    mask = s3d.extrude("flange trim", plan, height, both=True)
    ob = s3d.intersect(ob, mask)
    trim = s3d.at(s3d.box("lower trim", width, depth, height / 2), x=xmin - width / 2, z=-height / 2)
    ob = s3d.cut(ob, trim)
    return add_lips(ob, web_width, xmin, y - wall / 2, height, wall, lip)


def add_lips(ob, width, xmin, y, height, wall, lip):
    profile = s3d.poly(
        [
            (y - lip, height / 2 - wall),
            (y, height / 2 - wall),
            (y + wall / 4, height / 2 - wall - lip),
            (y - lip - wall / 4, height / 2 - wall - lip),
        ]
    )
    rib = s3d.at(s3d.extrude("retaining lip", profile, width, both=True), rx=90, rz=90, x=xmin + width / 2)
    other = s3d.transform(s3d.copy(rib), mirror="z")
    return s3d.join(ob, rib, other)
