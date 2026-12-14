import sand3d as s3d


def linear_slide_assembly():
    part_b = part_b_body()
    part_a_body = sliding_body(part_b, "part_a_body", x=-173.05, y=-32.58, z=47.65, ry=-90)
    return s3d.assembly("linear_slide_assembly", part_b, part_a_body)


def sliding_body(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_a_body = s3d.at(
        part_a_body_fn(
            f"{name}",
        ),
        on=frame,
    )
    s3d.joint(f"{name}_slide", part_a_body, frame, kind="prismatic", range=(-0.2, 1.6))
    return part_a_body


def part_b_body():
    slide_housing_piece = slide_housing("part_b_body_piece")
    slide_housing_piece = s3d.transform(slide_housing_piece, x=-0.01, y=-0.04, z=47.65)
    return s3d.group("part_b_body", slide_housing_piece)


def part_a_body_fn(name):
    part_a_body_piece = sliding_plate(f"{name}_piece")
    part_a_body_piece = s3d.transform(part_a_body_piece, x=0, y=0, z=-173.74, ry=90)
    return s3d.group(name, part_a_body_piece)


def sliding_plate(name):
    return s3d.extrude(name, s3d.rect(347.47, 4.33), 88.39, both=True)


def slide_housing(name, length=349.25, width=76.2, height=95.25, wall=4.7625, lip=3.175, groove=1.5875):
    w = width / 2
    h = height / 2
    a = -w + lip
    b = a + wall
    profile = s3d.poly(
        [
            (h, -w),
            (h, w),
            (-h, w),
            (-h, -w),
            (-h + wall, -w),
            (-h + wall, a),
            (-h + wall - groove, a),
            (-h + wall - groove, b),
            (-h + wall, b),
            (-h + wall, w - wall),
            (h - wall, w - wall),
            (h - wall, b),
            (h - wall + groove, b),
            (h - wall + groove, a),
            (h - wall, a),
            (h - wall, -w),
        ]
    )
    channel = s3d.at(s3d.extrude(name, profile, length, both=True), ry=90)
    channel = end_walls(channel, length, width, height, wall, lip)
    return channel


def end_walls(ob, length, width, height, wall, lip):
    front = -width / 2 + lip + wall
    depth = width / 2 - front
    end = s3d.at(
        s3d.extrude("end", s3d.rect(wall, depth), height, both=True),
        x=length / 2 - wall / 2,
        y=(front + width / 2) / 2,
    )
    other = s3d.transform(s3d.copy(end), mirror="x")
    ob = s3d.join(ob, end, other)
    extension = s3d.poly(
        [
            (-length / 2, -width / 2),
            (-length / 2 + wall, -width / 2),
            (-length / 2 + wall, -width / 2 + lip),
            (-length / 2 + wall - lip, -width / 2 + lip),
            (-length / 2 + wall - lip, front),
            (-length / 2, front),
        ]
    )
    return s3d.join(ob, s3d.extrude("end_lip", extension, height, both=True))
