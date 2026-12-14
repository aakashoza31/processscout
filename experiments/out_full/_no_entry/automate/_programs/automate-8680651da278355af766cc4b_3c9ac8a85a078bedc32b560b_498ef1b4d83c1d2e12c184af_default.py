import sand3d as s3d


def adjustable_wrench():
    wrench_base = wrench_base_body()
    jaw_carriage = carriage(wrench_base, "jaw_carriage", x=0.01, y=-7.78, z=69.97)
    return s3d.assembly("adjustable_wrench", wrench_base, jaw_carriage, jaw_carriage=jaw_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    jaw_carriage = s3d.at(jaw_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", jaw_carriage, frame, kind="prismatic", range=(-25, 0))
    return jaw_carriage


def wrench_base_body():
    fixed_wrench_piece = fixed_wrench("wrench_base_piece")
    fixed_wrench_piece = s3d.transform(fixed_wrench_piece, x=0.01, y=4.22, z=29.97, rx=0, ry=0, rz=0)
    return s3d.group("wrench_base", fixed_wrench_piece)


def jaw_carriage_body(name):
    movable_jaw_piece = movable_jaw(f"{name}_piece")
    movable_jaw_piece = s3d.transform(movable_jaw_piece, x=0, y=0.23, z=-20, rx=0, ry=0, rz=0)
    return s3d.group(name, movable_jaw_piece)


def fixed_wrench(
    name,
    w=22,
    d=24,
    h=60,
    stem_w=16,
    neck_w=10,
    waist_w=10,
    shoulder_z=9,
    neck_z=15,
    slope_z=16,
    top_depth=7,
    groove_w=3.75,
    groove_depth=9,
    foot=5,
    socket_d=7,
    socket_depth=24,
    socket_y=2,
):
    low = -h / 2
    high = h / 2
    front_step = -d / 2 + 3
    band_front = -6.5
    band_back = 2.5
    profile = s3d.poly(
        [
            (-stem_w / 2, -d / 2),
            (stem_w / 2, -d / 2),
            (stem_w / 2, front_step),
            (waist_w / 2, front_step),
            (waist_w / 2, band_front),
            (w / 2, band_front),
            (w / 2, band_back),
            (stem_w / 2, band_back),
            (stem_w / 2, d / 2),
            (-stem_w / 2, d / 2),
            (-stem_w / 2, band_back),
            (-w / 2, band_back),
            (-w / 2, band_front),
            (-waist_w / 2, band_front),
            (-waist_w / 2, front_step),
            (-stem_w / 2, front_step),
        ]
    )
    part = s3d.extrude(name, profile, h, both=True)
    shoulder_profile = s3d.poly(
        [
            (-w / 2, low),
            (w / 2, low),
            (w / 2, shoulder_z),
            (neck_w / 2, neck_z),
            (neck_w / 2, high),
            (-neck_w / 2, high),
            (-neck_w / 2, neck_z),
            (-w / 2, shoulder_z),
        ]
    )
    shoulders = s3d.at(s3d.extrude("shoulders", shoulder_profile, d, both=True), rx=90)
    part = s3d.intersect(part, shoulders)
    side_profile = s3d.poly(
        [
            (-d / 2, low),
            (d / 2, low),
            (d / 2, slope_z),
            (-d / 2 + groove_depth + top_depth, high),
            (-d / 2, high),
        ]
    )
    slope = s3d.at(s3d.extrude("slope", side_profile, w, both=True), rx=90, rz=90)
    part = s3d.intersect(part, slope)
    part = front_keyway(part, groove_w, groove_depth, d, h, foot)
    return hex_socket(part, socket_d, socket_depth, socket_y, low)


def front_keyway(part, width, depth, d, h, foot):
    tool = s3d.at(s3d.extrude("keyway", s3d.rect(width, depth), h - foot), y=-d / 2 + depth / 2, z=-h / 2 + foot)
    return s3d.cut(part, tool)


def hex_socket(part, diameter, depth, y, bottom):
    return s3d.pocket(part, s3d.polygon(6, diameter), depth=depth, on=s3d.Frame((0, y, bottom), normal=(0, 0, -1)))


def movable_jaw(
    name,
    w=22.13,
    d=15,
    h=50,
    wall=3,
    tongue=3.5,
    lip_y=2.83,
    back_y=8.71,
    shoulder_y=5.21,
    step=5,
    bore_d=30,
    bore_l=22.5,
    bore_y=-18.29,
):
    front = back_y - d
    floor = front + 2 * wall
    outer = w / 2
    inner = outer - wall
    lip = inner - wall
    half = tongue / 2
    outline = s3d.poly(
        [
            (-outer, front),
            (outer, front),
            (outer, shoulder_y),
            (lip, shoulder_y),
            (lip, lip_y),
            (inner, lip_y),
            (inner, floor),
            (half, floor),
            (half, back_y),
            (-half, back_y),
            (-half, floor),
            (-inner, floor),
            (-inner, lip_y),
            (-lip, lip_y),
            (-lip, shoulder_y),
            (-outer, shoulder_y),
        ]
    )
    jaw = s3d.at(s3d.extrude(name, outline, h - step), z=-h / 2)
    top = s3d.at(s3d.extrude("tongue_top", s3d.rect(tongue, d), step), y=(front + back_y) / 2, z=h / 2 - step)
    jaw = s3d.join(jaw, top)
    jaw = end_relief(jaw, tongue, back_y - floor, step, floor, -h / 2)
    return seat_relief(jaw, bore_d, bore_l, bore_y, -h / 2)


def end_relief(jaw, width, depth, height, y, z):
    tool = s3d.at(s3d.extrude("end_relief", s3d.rect(width, depth), height), y=y + depth / 2, z=z)
    return s3d.cut(jaw, tool)


def seat_relief(jaw, diameter, length, y, z):
    jaw = s3d.hole(jaw, diameter, on=s3d.Frame((0, y, z), (0, 0, -1)), depth=length)
    ball = s3d.at(s3d.sphere("seat_end", diameter), y=y, z=z + length - diameter / 2)
    return s3d.cut(jaw, ball)
