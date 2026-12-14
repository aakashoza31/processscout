import sand3d as s3d


def rotary_drilling_rig():
    part_c = part_c_body()
    boom = spinning_boom(part_c, "boom", x=-8400, z=33000, rz=-3.12)
    carriage = sliding_carriage(boom, "carriage", x=29952.93, y=1680.6, z=-3000, rx=90, rz=93.12)
    part_b_body = drill_string(carriage, "part_b_body", x=-50, z=-19333.85, rx=-90)
    return s3d.assembly("rotary_drilling_rig", part_c, boom, carriage, part_b_body)


def spinning_boom(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    boom = s3d.at(boom_body(f"{name}_boom"), on=frame)
    s3d.joint(f"{name}_spin", boom, frame, kind="continuous")
    return boom


def sliding_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage = s3d.at(carriage_body(f"{name}_carriage"), on=frame)
    s3d.joint(f"{name}_slide", carriage, frame, kind="prismatic", range=(-23816.2, 19283.8))
    return carriage


def drill_string(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_b_body = s3d.at(part_b_body_body(f"{name}_part_b_body"), on=frame)
    s3d.joint(f"{name}_slide", part_b_body, frame, kind="prismatic", range=(-3000, 3000))
    return part_b_body


def part_c_body():
    mast_base_piece = mast_base("mast_base_piece")
    mast_base_piece = s3d.transform(mast_base_piece, x=-8400, z=4000, rz=-3.12)
    mast_column_piece = mast_column("mast_column_piece")
    mast_column_piece = s3d.transform(mast_column_piece, x=-8400, z=16500)
    return s3d.group("part_c_body", mast_base_piece, mast_column_piece)


def boom_body(name):
    boom_piece = rotating_boom(f"{name}_piece")
    boom_piece = s3d.transform(boom_piece, x=8387.58, y=456.59, z=-2250, rz=93.12)
    return s3d.group(name, boom_piece)


def carriage_body(name):
    carriage_piece = drill_carriage(f"{name}_piece")
    carriage_piece = s3d.transform(carriage_piece, x=-50, y=50, z=-19333.85, rx=90)
    return s3d.group(name, carriage_piece)


def part_b_body_body(name):
    part_b_body_piece = rod(f"{name}_piece", d=80, length=30000)
    part_b_body_piece = s3d.transform(part_b_body_piece, z=-14487.33)
    return s3d.group(name, part_b_body_piece)


def drill_carriage(name, width=100, depth=100, height=100, bore_d=80):
    body = s3d.extrude(name, s3d.rect(width, depth), height, both=True)
    s3d.hole(body, bore_d)
    return body


def rod(name, d=80, length=30000):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True))


def mast_base(name, w=4500, d=4500, h=8000, bore_d=2000):
    mast = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    s3d.hole(mast, bore_d)
    return mast


def mast_column(name):
    return rod(name, d=2000, length=33000)


def rotating_boom(name, width=3000, length=43200, height=4500, end_length=4000, relief=100, bore_d=2000, bore_y=8400):
    beam_depth = height * 2 / 3
    drop = height - beam_depth
    beam = s3d.at(s3d.extrude(name, s3d.rect(width, length), beam_depth, both=True), z=drop / 2)
    heel = s3d.at(
        s3d.extrude("end_drop", s3d.rect(width, end_length), drop, both=True),
        y=(length - end_length) / 2,
        z=-(height - drop) / 2,
    )
    beam = s3d.join(beam, heel)
    beam = underside_relief(beam, length - end_length, relief, -end_length / 2, height / 2 - beam_depth)
    return pivot_bore(beam, bore_d, bore_y, height / 2, beam_depth)


def underside_relief(beam, length, size, y, bottom):
    tool = s3d.at(s3d.extrude("relief", s3d.rect(size, length), size), y=y, z=bottom)
    return s3d.cut(beam, tool)


def pivot_bore(beam, diameter, y, top, depth):
    return s3d.hole(beam, diameter, depth=depth, on=s3d.Frame((0, y, top)))
