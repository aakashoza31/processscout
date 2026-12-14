import math
import sand3d as s3d


def three_jaw_chuck():
    part_a = part_a_body()
    rear_jaw_carriage = jaw_carriage(part_a, "rear_jaw_carriage", y=-17.9, z=12.7, rx=90, range=(-41.5, 17.1))
    left_jaw_carriage = jaw_carriage(part_a, "left_jaw_carriage", x=-15.5, y=8.95, z=12.7, rx=90, rz=-120)
    right_jaw_carriage = jaw_carriage(part_a, "right_jaw_carriage", x=15.5, y=8.95, z=12.7, rx=90, rz=120)
    return s3d.assembly("three_jaw_chuck", part_a, rear_jaw_carriage, left_jaw_carriage, right_jaw_carriage)


def jaw_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, range=(-54.3, 29.9)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage = s3d.at(jaw_carriage_body(name), on=frame)
    return s3d.joint(f"{name}_slide", carriage, frame, kind="prismatic", range=range)


def part_a_body():
    housing = s3d.transform(chuck_housing("part_a_chuck_housing"), z=7.5)
    carrier = s3d.transform(jaw_carrier("part_a_jaw_carrier"), y=-1.51, z=12.35)
    return s3d.group("part_a_body", housing, carrier)


def jaw_carriage_body(name):
    piece = s3d.transform(chuck_jaw(f"{name}_piece"), z=-5.7, rx=-90)
    return s3d.group(name, piece)


def chuck_housing(
    name,
    diameter=70,
    thickness=15,
    rim_bore=66,
    hub_bore=25,
    web_height=6,
    scallop_d=34.41,
    scallop_radius=34.7,
    end_d=12,
    end_radius=27,
    screw_d=5.75,
    bevel=1,
):
    body = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    s3d.hole(body, rim_bore)
    web = s3d.at(s3d.extrude("web", s3d.circle(rim_bore + bevel), web_height), z=-thickness / 2)
    opening = window_profile(rim_bore / 2, scallop_d / 2, scallop_radius, end_d / 2, end_radius)
    tools = s3d.at(s3d.extrude("windows", opening, web_height + 2 * bevel), on=s3d.ring(3, 0), z=-thickness / 2 - bevel)
    s3d.cut(web, tools)
    s3d.hole(web, hub_bore)
    s3d.chamfer(web, bevel, edges="top bottom")
    s3d.hole(web, screw_d, on=s3d.ring(3, diameter / 4, start=90))
    s3d.join(body, web)
    return body


def window_profile(outer_r, scallop_r, scallop_pitch, end_r, end_pitch):
    a = 240
    inner_r = scallop_pitch - scallop_r
    delta = math.degrees(
        math.acos((scallop_pitch**2 + end_pitch**2 - (scallop_r + end_r) ** 2) / (2 * scallop_pitch * end_pitch))
    )
    b = a - delta
    cx = scallop_pitch * math.cos(math.radians(a))
    cy = scallop_pitch * math.sin(math.radians(a))
    ex = end_pitch * math.cos(math.radians(b))
    ey = end_pitch * math.sin(math.radians(b))
    t = math.degrees(math.atan2(ey - cy, ex - cx))
    return s3d.poly(
        [
            s3d.arc(center=(0, 0), r=inner_r, start=540 - a, end=a),
            s3d.arc(center=(cx, cy), r=scallop_r, start=a - 180, end=t),
            s3d.arc(center=(ex, ey), r=end_r, start=t - 180, end=b - 360),
            s3d.arc(center=(0, 0), r=outer_r, start=b, end=540 - b),
            s3d.arc(center=(-ex, ey), r=end_r, start=540 - b, end=360 - t),
            s3d.arc(center=(-cx, cy), r=scallop_r, start=180 - t, end=360 - a),
        ]
    )


def chuck_jaw(
    name,
    width=8.46,
    depth=11.4,
    height=11.2,
    bore_d=5.75,
    bore_depth=5,
    groove_d=6,
    groove_y=7.2,
    taper=5,
    nose_angle=30,
    rim=0.5,
):
    front = groove_y - width / 2 * math.tan(math.radians(nose_angle))
    outline = s3d.poly(
        [(-width / 2, -depth / 2), (width / 2, -depth / 2), (width / 2, front), (0, groove_y), (-width / 2, front)]
    )
    body = s3d.extrude(name, outline, height, both=True)
    body = side_taper(body, width, depth, height, taper)
    s3d.hole(body, groove_d, on=s3d.Frame((0, groove_y, height / 2)))
    s3d.fillet(body, rim, edges="hole")
    s3d.hole(body, bore_d, on=s3d.bbox(body, "-Y").move(z=height / 2), depth=bore_depth)
    return body


def side_taper(body, width, depth, height, angle):
    top_width = width - 2 * height * math.tan(math.radians(angle))
    profile = s3d.poly(
        [(-width / 2, -height / 2), (width / 2, -height / 2), (top_width / 2, height / 2), (-top_width / 2, height / 2)]
    )
    tool = s3d.extrude("taper envelope", profile, depth * 2, both=True)
    tool = s3d.at(tool, rx=90)
    return s3d.intersect(body, tool)


def jaw_carrier(
    name,
    w=48.92,
    d=47.93,
    t=12.7,
    hub=19.05,
    boss_d=9.75,
    bolt_d=6.5,
    pitch=17.5,
    cy=1.51,
    rail_w=11,
    wall=2,
    end_y=-23.89,
    cross_y=-17.39,
    web=3,
    scallop_d=12.7,
):
    bottom = -t / 2
    plate = s3d.at(s3d.cylinder(name, 2 * pitch, web), z=bottom)
    bosses = s3d.at(s3d.cylinder("bolt_boss", boss_d, 2 * web), on=s3d.ring(3, pitch, start=90), z=bottom)
    s3d.join(plate, bosses)
    jaw = make_channel(rail_w, wall, t, end_y - cy, cross_y - cy, bottom, web - wall)
    s3d.join(plate, s3d.at(jaw, on=s3d.ring(3, 0)))
    clear_channel(plate, rail_w - 2 * wall, cross_y - cy + wall / 2, t, web - wall)
    s3d.hole(plate, hub)
    s3d.hole(plate, bolt_d, on=s3d.ring(3, pitch, start=90))
    scallop_base(plate, scallop_d, cy, bottom, web + 1)
    return s3d.transform(plate, y=cy)


def make_channel(width, wall, height, end_y, cross_y, bottom, floor):
    length = -end_y
    root = s3d.extrude("channel", s3d.rect(width, wall), floor, both=True)
    channel = s3d.at(s3d.extrude("rails", s3d.rect(width, length, r=floor / 2), height), y=end_y / 2, z=bottom)
    recess = s3d.at(s3d.box("open_channel", width - 2 * wall, length, height), y=end_y / 2 + wall, z=bottom + floor)
    s3d.cut(channel, recess)
    bar = s3d.at(s3d.box("crossbar", width - 2 * wall, wall, height), y=cross_y, z=bottom)
    s3d.join(root, channel, bar)
    for radial_y in (end_y + wall / 2, cross_y):
        s3d.hole(root, 5.75, on=s3d.Frame((0, radial_y + wall / 2, 0.35), normal=(0, 1, 0)), depth=wall)
    return root


def clear_channel(part, width, inner_y, height, floor):
    s3d.pocket(
        part, s3d.rect(width, -inner_y), depth=height - floor, on=s3d.ring(3, 0).move(y=inner_y / 2, z=height / 2)
    )


def scallop_base(part, diameter, cy, bottom, depth):
    sx = 11.85
    sy = -17.96 - cy
    radius = math.hypot(sx, sy)
    angle = math.degrees(math.atan2(sy, sx))
    s3d.hole(part, diameter, on=s3d.ring(3, radius, start=angle, on=s3d.Frame((0, 0, bottom + depth))), depth=depth)
    s3d.hole(
        part, diameter, on=s3d.ring(3, radius, start=180 - angle, on=s3d.Frame((0, 0, bottom + depth))), depth=depth
    )
