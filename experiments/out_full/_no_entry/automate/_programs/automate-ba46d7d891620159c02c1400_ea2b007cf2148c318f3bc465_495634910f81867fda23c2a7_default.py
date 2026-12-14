import math
import sand3d as s3d


def piston_rod_assembly():
    rod_and_cap = rod_and_cap_body()
    part_d_body = spinning_body(rod_and_cap, "part_d_body", x=0.25, y=108.75, z=32.36)
    part_b_body = spinning_body_(part_d_body, "part_b_body", z=52.82, rz=100.22)
    return s3d.assembly("piston_rod_assembly", rod_and_cap, part_d_body, part_b_body)


def spinning_body(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_d_body = s3d.at(part_d_body_function(f"{name}_part_d_body"), on=frame)
    s3d.joint(f"{name}_spin", part_d_body, frame, kind="continuous")
    return part_d_body


def spinning_body_(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_b_body = s3d.at(part_b_body_function(f"{name}_part_b_body"), on=frame)
    s3d.joint(f"{name}_spin", part_b_body, frame, kind="continuous")
    return part_b_body


def rod_and_cap_body():
    big_end_cap_piece = s3d.transform(big_end_cap("big_end_cap_piece"), x=0.26, y=-132.21, z=44.86, rz=-90)
    connecting_rod_piece = s3d.transform(connecting_rod("connecting_rod_piece"), x=0.26, y=6.44, z=44.86, rz=-90)
    return s3d.group("rod_and_cap", big_end_cap_piece, connecting_rod_piece)


def part_d_body_function(name):
    part_d_body_piece = s3d.transform(piston(f"{name}_piece"), x=-0.27, y=4.99, z=12.69, ry=-90, rz=-86.85)
    return s3d.group(name, part_d_body_piece)


def part_b_body_function(name):
    part_b_body_piece = s3d.transform(wrist_pin(f"{name}_piece"), z=-40, ry=90)
    return s3d.group(name, part_b_body_piece)


def big_end_cap(name, w=38.07, d=90, h=25, bore_d=50, rim_d=60, web=12, ear_length=18, hole_d=6):
    left = -w / 2
    shoulder = left + ear_length
    half_span = rim_d / 2
    bevel = web
    outline = s3d.poly(
        [
            (left, -(d - web) / 2),
            (shoulder, -(d - web) / 2),
            (shoulder, -half_span),
            (w / 2 - bevel, -half_span),
            (w / 2, -half_span + bevel),
            (w / 2, half_span - bevel),
            (w / 2 - bevel, half_span),
            (shoulder, half_span),
            (shoulder, (d - web) / 2),
            (left, (d - web) / 2),
        ]
    )
    body = s3d.extrude(name, outline, web, both=True)
    rib = s3d.at(s3d.extrude("bearing_rib", s3d.circle(rim_d), h, both=True), x=left)
    clip = s3d.at(s3d.extrude("half_space", s3d.rect(rim_d, rim_d), h, both=True), x=left + rim_d / 2)
    rib = s3d.intersect(rib, clip)
    body = s3d.join(body, rib)
    body = bearing_bore(body, left, bore_d)
    return drilled_ears(body, left, ear_length, d, web, hole_d)


def bearing_bore(body, axis_x, diameter):
    return s3d.hole(body, diameter, on=s3d.Frame((axis_x, 0, 0)))


def drilled_ears(body, left, length, span, diameter, hole_d):
    ear = s3d.at(
        s3d.extrude("ear", s3d.circle(diameter), length, both=True), x=left + length / 2, y=(span - diameter) / 2, ry=90
    )
    body = s3d.join(body, ear, s3d.transform(s3d.copy(ear), mirror="y"))
    frames = s3d.grid(2, 1, span - diameter, on=s3d.Frame((left, 0, 0), normal=(-1, 0, 0)))
    return s3d.hole(body, hole_d, on=frames)


def wrist_pin(name, length=80, diameter=25, tip_diameter=21):
    half_length = length / 2
    chamfer_length = (diameter - tip_diameter) / 2
    profile = [
        (0, -half_length),
        (tip_diameter / 2, -half_length),
        (diameter / 2, -half_length + chamfer_length),
        (diameter / 2, half_length - chamfer_length),
        (tip_diameter / 2, half_length),
        (0, half_length),
    ]
    return s3d.at(s3d.revolve(name, profile), ry=90)


def connecting_rod(
    name,
    length=239.63,
    width=90,
    thick=25,
    small_d=35,
    small_bore=25,
    big_d=60,
    big_bore=50,
    web_thick=12,
    shank_width=25,
    lug_length=15,
    lug_d=12,
    bolt_d=6,
    end_offset=0.28,
    blend_offset=49.11,
):
    small_x = -length / 2 + small_d / 2
    end_x = length / 2
    big_x = end_x - end_offset
    blend_x = big_x - blend_offset
    blend_radius = big_d / 2
    blend_y = shank_width / 2 + blend_radius
    angle = math.degrees(math.asin(shank_width / 2 / blend_radius))
    transition_x = blend_x + math.sqrt(blend_radius**2 - (shank_width / 2) ** 2)
    profile = s3d.poly(
        [
            (small_x, shank_width / 2),
            (blend_x, shank_width / 2),
            s3d.arc(center=(blend_x, blend_y), r=blend_radius, start=-90, end=-angle),
            (end_x, big_d / 2),
            (end_x, -big_d / 2),
            (transition_x, -big_d / 2),
            s3d.arc(center=(blend_x, -blend_y), r=blend_radius, start=angle, end=90),
            (small_x, -shank_width / 2),
        ]
    )
    rod = s3d.extrude(name, profile, web_thick, both=True)
    small = s3d.at(s3d.extrude("small_end", s3d.circle(small_d), thick, both=True), x=small_x)
    big = s3d.at(s3d.extrude("big_end", s3d.circle(big_d), thick, both=True), x=big_x)
    trim = s3d.at(s3d.extrude("open_side", s3d.rect(big_d, big_d * 2), thick * 2, both=True), x=end_x + big_d / 2)
    big = s3d.cut(big, trim)
    rod = s3d.join(rod, small, big)
    rod = end_bores(rod, small_x, big_x, small_bore, big_bore)
    rod = clamp_lugs(rod, end_x, width, lug_length, lug_d, bolt_d)
    return shank_recess(rod, small_x, blend_x, web_thick, shank_width)


def end_bores(rod, small_x, big_x, small_d, big_d):
    rod = s3d.hole(rod, small_d, on=(small_x, 0))
    return s3d.hole(rod, big_d, on=(big_x, 0))


def clamp_lugs(rod, end_x, width, length, d, bore):
    frame = s3d.Frame((end_x - length, width / 2 - d / 2 - bore / 2, 0), (1, 0, 0), up=(0, 0, 1))
    lug = s3d.extrude("clamp", s3d.slot(d + bore, d), length, on=frame)
    rod = s3d.join(rod, lug, s3d.transform(s3d.copy(lug), mirror="y"))
    bolt_frame = s3d.Frame((end_x, 0, 0), (1, 0, 0), up=(0, 0, 1))
    return s3d.hole(rod, bore, on=s3d.grid(2, 1, width - d, on=bolt_frame))


def shank_recess(rod, small_x, big_x, t, w):
    span = big_x - small_x - w
    for side in (-1, 1):
        rod = s3d.pocket(
            rod,
            s3d.slot(span, w * 0.6),
            depth=t / 4,
            on=s3d.Frame(((small_x + big_x) / 2, 0, side * t / 2), (0, 0, side)),
        )
    return rod


def piston(
    name,
    diameter=90,
    height=70,
    wall=5,
    crown=15,
    pin_d=25,
    boss_d=35,
    boss_inner=31.17,
    pin_z=-5,
    groove_depth=2,
    groove_width=2,
    groove_pitch=5,
    bevel=2.5,
    recess_w=24,
    recess_d=15,
):
    skirt = s3d.extrude(name, s3d.circle(diameter), height, both=True)
    envelope = s3d.copy(skirt)
    s3d.pocket(skirt, s3d.circle(diameter - 2 * wall), depth=height - crown, on=skirt.face("bottom"))
    add_pin_bosses(skirt, envelope, diameter, boss_d, boss_inner, pin_z)
    s3d.hole(skirt, pin_d, depth=diameter, on=s3d.Frame((diameter / 2, 0, pin_z), normal=(1, 0, 0)))
    ring_grooves(skirt, diameter, height / 2 - wall - groove_width / 2, groove_width, groove_depth, groove_pitch)
    s3d.chamfer(skirt, bevel, edges="top", angle=45)
    s3d.pocket(skirt, s3d.rect(recess_w, recess_d, r=groove_depth), depth=groove_depth, on=skirt.face("top"))
    return skirt


def add_pin_bosses(ob, envelope, diameter, boss_d, inner, z):
    length = diameter / 2 - inner
    boss = s3d.at(s3d.extrude("pin boss", s3d.circle(boss_d), length, both=True), x=inner + length / 2, z=z, ry=90)
    opposite = s3d.transform(s3d.copy(boss), mirror="x")
    bosses = s3d.join(boss, opposite)
    s3d.intersect(bosses, envelope)
    s3d.join(ob, bosses)


def ring_grooves(ob, diameter, top_center, width, depth, pitch):
    cutter = s3d.extrude("ring groove", s3d.circle(diameter + depth), width, both=True)
    s3d.hole(cutter, diameter - 2 * depth)
    frames = s3d.grid(1, 2, 0, pitch, on=s3d.Frame((0, 0, top_center - pitch / 2), normal=(0, -1, 0), up=(0, 0, 1)))
    s3d.cut(ob, s3d.at(cutter, on=frames, rx=90))
