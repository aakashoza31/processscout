import sand3d as s3d


def hydraulic_cylinder():
    cylinder_assembly = cylinder_assembly_body()
    front_bracket = bracket(cylinder_assembly, "front_bracket", x=-675.71, y=95.74, z=334.82, ry=-90)
    rear_bracket = bracket(
        cylinder_assembly,
        "rear_bracket",
        x=1348.82,
        z=261.4,
        rx=90,
        rz=90,
        piece_rx=-90,
        piece_rz=0,
        piece_x=0,
        piece_y=0.43,
        piece_z=0,
        range=(-2697.6, 0),
    )
    return s3d.assembly("hydraulic_cylinder", cylinder_assembly, front_bracket, rear_bracket)


def bracket(
    parent,
    name,
    x=0,
    y=0,
    z=0,
    rx=0,
    ry=0,
    rz=0,
    piece_x=-72.99,
    piece_y=-95.74,
    piece_z=58.27,
    piece_rx=90,
    piece_rz=90,
    range=(-731.4, 614.8),
):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    bracket_body_piece = s3d.at(bracket_body(f"{name}", piece_x, piece_y, piece_z, piece_rx, piece_rz), on=frame)
    s3d.joint(f"{name}_slide", bracket_body_piece, frame, kind="prismatic", range=range)
    return bracket_body_piece


def cylinder_assembly_body():
    piston_rod_piece = s3d.transform(rod("piston_rod_piece", 168.28, 1371.6), x=-675.71, y=0, z=232.65, rz=90)
    tie_rod_1_piece = s3d.transform(rod("tie_rod_1_piece", 33.4, 1371.6), x=-675.71, y=-36.29, z=376.46, rz=90)
    cylinder_head_piece = s3d.transform(cylinder_head("cylinder_head_piece"), x=-1157.53, y=0, z=261.4)
    tie_rod_2_piece = s3d.transform(rod("tie_rod_2_piece", 33.4, 1371.6), x=-675.71, y=95.74, z=334.82, rz=90)
    cylinder_barrel_piece = s3d.transform(cylinder_barrel("cylinder_barrel_piece"), x=-957.47, y=0, z=261.4, ry=-90)
    tie_rod_3_piece = s3d.transform(rod("tie_rod_3_piece", 33.4, 1371.6), x=-675.71, y=-95.74, z=334.82, rz=90)
    tie_rod_4_piece = s3d.transform(rod("tie_rod_4_piece", 33.4, 1371.6), x=-675.71, y=36.29, z=376.46, rz=90)
    return s3d.group(
        "cylinder_assembly",
        piston_rod_piece,
        tie_rod_1_piece,
        cylinder_head_piece,
        tie_rod_2_piece,
        cylinder_barrel_piece,
        tie_rod_3_piece,
        tie_rod_4_piece,
    )


def bracket_body(name, x=-72.99, y=-95.74, z=58.27, rx=90, rz=90):
    piece = s3d.transform(mounting_bracket(f"{name}_piece"), x=x, y=y, z=z, rx=rx, rz=rz)
    return s3d.group(name, piece)


def rod(name, d, length):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True), rx=90)


def cylinder_head(
    name,
    length=124.84,
    flange_d=483,
    bore_d=304.8,
    flange_back=-51.58,
    flange_front=-19.78,
    rear=-57.93,
    nose_d=323.9,
    cone_base_d=365,
    bolt_d=25.4,
    bolt_radius=215.9,
):
    front = length / 2
    section = [
        (bore_d / 2, rear),
        (186.13, rear),
        (188.62, -52.07),
        (192.38, -52.07),
        (194.87, rear),
        (194.87, flange_back),
        (flange_d / 2, flange_back),
        (flange_d / 2, flange_front),
        (cone_base_d / 2, flange_front),
        (nose_d / 2, 49.92),
        (nose_d / 2, 56.32),
        (154, front),
        (bore_d / 2, front),
    ]
    part = s3d.revolve(name, section)
    part = s3d.transform(part, ry=90)
    bolt_holes(part, bolt_d, bolt_radius, flange_back, flange_front)
    return part


def bolt_holes(part, diameter, radius, back, front):
    return s3d.hole(part, diameter, on=s3d.ring(12, radius, on=s3d.Frame((front, 0, 0), normal=(1, 0, 0))))


def mounting_bracket(name, outer_d=292.1, thickness=25.4, bore_d=177.8, small_d=38.1, lower_d=31.75):
    plate = s3d.at(s3d.extrude(name, s3d.circle(outer_d), thickness, both=True), rx=90)
    s3d.hole(plate, bore_d, on=s3d.Frame((0, 0, -29.18), normal=(0, 1, 0)))
    s3d.hole(
        plate,
        small_d,
        on=[
            s3d.Frame((36.29, 0, 114.63), normal=(0, 1, 0)),
            s3d.Frame((-36.29, 0, 114.63), normal=(0, 1, 0)),
            s3d.Frame((-95.74, 0, 72.99), normal=(0, 1, 0)),
            s3d.Frame((95.74, 0, 72.99), normal=(0, 1, 0)),
        ],
    )
    s3d.hole(plate, lower_d, on=s3d.Frame((0, 0, -146.48), normal=(0, 1, 0)))
    return plate


def cylinder_barrel(name, height=381, lower_outer=457, upper_outer=324, lower_inner=437.96, upper_inner=304.96):
    profile = [
        (lower_outer / 2, 0),
        (lower_outer / 2, 9.52),
        (upper_outer / 2, height),
        (upper_inner / 2, height),
        (lower_inner / 2, 9.52),
        (lower_inner / 2, 0),
    ]
    barrel = s3d.revolve(name, profile)
    return s3d.transform(barrel, z=-237.29)
