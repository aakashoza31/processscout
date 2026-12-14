import sand3d as s3d


def workbench_fixture():
    part_c = part_c_body()
    handle_carriage = carriage(part_c, "handle_carriage", x=-67.54, y=-53.88, z=291.19, rx=90, ry=22.21)
    return s3d.assembly("workbench_fixture", part_c, handle_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    handle_carriage = s3d.at(handle_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", handle_carriage, frame, kind="prismatic", range=(-473.6, 365.7))
    s3d.joint(f"{name}_spin", handle_carriage, frame, kind="continuous")
    return handle_carriage


def part_c_body():
    mounting_block_piece = s3d.transform(
        mounting_block("mounting_block_piece"), x=-159.58, y=-101.57, z=308.66, rx=0, ry=0, rz=0
    )
    fixture_base_piece = s3d.transform(fixture_base("fixture_base_piece"), x=-0.01, y=0.03, z=326.36, rx=0, ry=0, rz=0)
    return s3d.group("part_c_body", mounting_block_piece, fixture_base_piece)


def handle_carriage_body(name):
    handle_carriage_piece = s3d.transform(control_handle(f"{name}_piece"), x=-95.27, y=-109.05, z=0, rx=-90, ry=0, rz=0)
    return s3d.group(name, handle_carriage_piece)


def mounting_block(name):
    return s3d.extrude(name, s3d.rect(25.4, 25.4), 47.63, both=True)


def control_handle(
    name,
    width=205.33,
    depth=75.09,
    height=232.88,
    rod=12.7,
    stem_x=4.52,
    knee_z=29.6,
    grip_start=35.6,
    grip_corner=83.3,
    grip_end=47.7,
):
    radius = rod / 2
    top = height / 2 - radius
    left = -width / 2 + radius
    right = width / 2 - radius
    stem = bent_stem(name, left, -top, stem_x, knee_z, top, grip_start, rod)
    grip = open_grip("grip", grip_start, grip_corner, grip_end, right, depth / 2 - radius, top, rod)
    return s3d.join(stem, grip)


def bent_stem(name, left, bottom, x, knee, top, end, d):
    return s3d.wire(name, [(left, 0, bottom), (x, 0, knee), (x, 0, top), (end, 0, top)], d, fillet=d / 2)


def open_grip(name, start, corner, end, right, half_depth, z, d):
    return s3d.wire(
        name,
        [
            (start, 0, z),
            (corner, half_depth, z),
            (right, half_depth - d / 2, z),
            (right, -half_depth + d / 2, z),
            (corner, -half_depth, z),
            (end, -d / 2, z),
        ],
        d,
    )


def fixture_base(
    name,
    w=1151.7,
    d=914.4,
    h=652.69,
    wall=125.92,
    valley_end=-246.73,
    step_end=-230.85,
    shoulder=-149.1,
    lip=-107.82,
    tongue_end=438.15,
    floor=145.14,
    step=19.05,
    rise=47.62,
    ledge=66.68,
    cap=6.35,
):
    bottom = -h / 2
    z1 = bottom + floor
    z2 = z1 + step
    z3 = z2 + rise
    z4 = z3 + ledge
    z5 = z4 + cap
    outline = s3d.poly(
        [
            (-w / 2, bottom),
            (w / 2, bottom),
            (w / 2, z5),
            (lip, z5),
            (lip, z4),
            (shoulder, z4),
            (shoulder, z3),
            (step_end, z3),
            (step_end, z2),
            (valley_end, z2),
            (valley_end, z1),
            (-w / 2 + wall, z1),
            (-w / 2 + wall, h / 2),
            (-w / 2, h / 2),
        ]
    )
    base = s3d.extrude(name, outline, d * 2 / 3, both=True)
    base = s3d.at(base, rx=90, y=d / 6)
    tongue = s3d.extrude("tongue", s3d.rect(tongue_end - shoulder, d / 3), z5 - bottom, both=True)
    tongue = s3d.at(tongue, x=(tongue_end + shoulder) / 2, y=-d / 3, z=(bottom + z5) / 2)
    return s3d.join(base, tongue)
