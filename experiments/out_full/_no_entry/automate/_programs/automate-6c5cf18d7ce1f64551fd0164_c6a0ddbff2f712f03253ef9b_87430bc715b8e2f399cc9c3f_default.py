import math
import sand3d as s3d


def piston_mechanism():
    piston_carriage = piston_carriage_body()
    part_d_body = cylinder(piston_carriage, "part_d_body", x=0.04, y=0.05, z=159.6)
    part_b_body = connecting_rod(piston_carriage, "part_b_body", x=0.03, y=-37.52, z=134.65, rx=90)
    return s3d.assembly("piston_mechanism", piston_carriage, part_d_body, part_b_body)


def cylinder(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_d_body = s3d.at(part_d_body_fn(f"{name}_body"), on=frame)
    s3d.joint(f"{name}_slide", part_d_body, frame, kind="prismatic", range=(0, 34.7))
    return part_d_body


def connecting_rod(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_b_body = s3d.at(part_b_body_fn(f"{name}_body"), on=frame)
    s3d.joint(f"{name}_slide", part_b_body, frame, kind="prismatic", range=(-16.1, 16.9))
    s3d.joint(f"{name}_spin", part_b_body, frame, kind="continuous")
    return part_b_body


def piston_carriage_body():
    wrist_pin_piece = s3d.transform(wrist_pin("wrist_pin"), x=0.03, y=-0.52, z=134.65)
    piston_piece = s3d.transform(piston("piston"), x=0.04, y=0.05, z=162.1)
    return s3d.group("piston_carriage", wrist_pin_piece, piston_piece)


def part_d_body_fn(name):
    piece = s3d.transform(part_d(name + "_piece"), x=-0.01, y=0, z=-29.71)
    return s3d.group(name, piece)


def part_b_body_fn(name):
    piece = s3d.transform(part_b(name + "_piece"), x=0, y=-62.51, z=-38, rx=-90)
    return s3d.group(name, piece)


def wrist_pin(name):
    ob = s3d.extrude(name, s3d.circle(14.6), 74.0, both=True)
    s3d.hole(ob, 12.6)
    return s3d.at(ob, rx=90)


def part_b(
    name,
    w=55,
    d=20,
    h=144.23,
    corner=5,
    shoulder_r=18,
    stem_w=10.1,
    head_w=19.2,
    eye=15.2,
    big_eye=45,
    lower_z=-44.61,
    upper_z=62.51,
    shoulder_z=0.89,
    groove_w=4,
    groove_l=54,
    groove_z=22.41,
    groove_depth=2.5,
):
    bottom = -h / 2
    top = h / 2
    base_top = shoulder_z - shoulder_r
    sx = stem_w / 2
    head_bottom = upper_z - (top - upper_z)
    outline = s3d.poly(
        [
            (-w / 2 + corner, bottom),
            (w / 2 - corner, bottom),
            s3d.arc((w / 2 - corner, bottom + corner), corner, 270, 360),
            (w / 2, base_top - corner),
            s3d.arc((w / 2 - corner, base_top - corner), corner, 0, 90),
            (sx + shoulder_r, base_top),
            s3d.arc((sx + shoulder_r, shoulder_z), shoulder_r, 270, 180),
            (sx, head_bottom),
            (head_w / 2 - corner, head_bottom),
            s3d.arc((head_w / 2 - corner, head_bottom + corner), corner, 270, 360),
            (head_w / 2, top - corner),
            s3d.arc((head_w / 2 - corner, top - corner), corner, 0, 90),
            (-head_w / 2 + corner, top),
            s3d.arc((-head_w / 2 + corner, top - corner), corner, 90, 180),
            (-head_w / 2, head_bottom + corner),
            s3d.arc((-head_w / 2 + corner, head_bottom + corner), corner, 180, 270),
            (-sx, head_bottom),
            (-sx, shoulder_z),
            s3d.arc((-sx - shoulder_r, shoulder_z), shoulder_r, 0, -90),
            (-w / 2 + corner, base_top),
            s3d.arc((-w / 2 + corner, base_top - corner), corner, 90, 180),
            (-w / 2, bottom + corner),
            s3d.arc((-w / 2 + corner, bottom + corner), corner, 180, 270),
        ]
    )
    rod = s3d.at(s3d.extrude(name, outline, d, both=True), rx=90)
    eye_bore(rod, big_eye, lower_z, d)
    eye_bore(rod, eye, upper_z, d)
    stem_recesses(rod, groove_w, groove_l, groove_z, d, groove_depth)
    return rod


def eye_bore(ob, diameter, height, depth):
    s3d.hole(ob, diameter, on=s3d.Frame((0, -depth / 2, height), normal=(0, 1, 0)))


def stem_recesses(ob, width, length, height, depth, inset):
    front = s3d.Frame((0, -depth / 2, height), normal=(0, -1, 0))
    back = s3d.Frame((0, depth / 2, height), normal=(0, 1, 0))
    s3d.pocket(ob, s3d.rect(width, length, r=0.5), depth=inset, on=front)
    s3d.pocket(ob, s3d.rect(width, length, r=0.5), depth=inset, on=back)


def piston(name, d=89.02, bore_d=81.02, h=65, bore_h=60):
    wall_h = h - 5
    wall = s3d.at(s3d.extrude(name + "_wall", s3d.circle(d), wall_h, both=True), z=-2.5)
    cap = s3d.at(s3d.extrude(name + "_cap", s3d.circle(88.71), 5, both=True), z=30)
    s3d.join(wall, cap)
    s3d.hole(wall, bore_d, depth=bore_h, on=s3d.bbox(wall, "-Z"))
    return wall


def part_d(
    name,
    diameter=80.62,
    height=60,
    bore_d=70.71,
    pin_d=15,
    cavity_depth=43.71,
    pin_z=4.76,
    groove_d=78.64,
    groove_width=2,
    groove_pitch=2.5,
    groove_start=21,
    relief_height=5.93,
    relief_y=22.5,
):
    body = s3d.extrude(name, s3d.circle(diameter), height, both=True)
    s3d.hole(body, bore_d, depth=cavity_depth, on=body.face("-Z"))
    pin_bores(body, pin_d, pin_z, diameter)
    ring_grooves(body, diameter, groove_d, groove_width, groove_pitch, groove_start)
    skirt_reliefs(body, diameter, height, relief_height, relief_y)
    return body


def pin_bores(body, diameter, z, outside):
    frame = s3d.Frame((0, -outside / 2, z), normal=(0, -1, 0))
    s3d.hole(body, diameter, on=frame)


def ring_grooves(body, outside, root, width, pitch, start):
    profile = s3d.poly([(root / 2, -width / 2), (outside, -width / 2), (outside, width / 2), (root / 2, width / 2)])
    tool = s3d.revolve("ring groove", profile)
    frames = s3d.grid(3, px=pitch, on=s3d.Frame((0, 0, start + width / 2 + pitch), normal=(1, 0, 0), up=(0, 1, 0)))
    s3d.cut(body, s3d.at(tool, on=frames, ry=90))


def skirt_reliefs(body, diameter, height, rise, y):
    profile = s3d.poly(
        [
            (y, -height / 2 - rise),
            (diameter, -height / 2 - rise),
            (diameter, -height / 2 + rise),
            (y + rise, -height / 2 + rise),
            s3d.arc(center=(y + rise, -height / 2), r=rise, start=90, end=180),
        ]
    )
    tool = s3d.extrude("skirt relief", profile, diameter * 2, both=True)
    tool = s3d.at(tool, rx=90, rz=90)
    twin = s3d.transform(s3d.copy(tool), mirror="y")
    s3d.cut(body, tool, twin)
