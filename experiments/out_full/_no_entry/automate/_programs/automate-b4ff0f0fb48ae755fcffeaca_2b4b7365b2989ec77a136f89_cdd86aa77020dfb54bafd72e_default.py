import sand3d as s3d


def vertical_sliding_stand():
    stand_structure = stand_structure_body()
    sliding_carriage = carriage(stand_structure, "sliding_carriage", y=-133.3, z=1238.3)
    return s3d.assembly("vertical_sliding_stand", stand_structure, sliding_carriage, sliding_carriage=sliding_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_carriage = s3d.at(sliding_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", sliding_carriage, frame, kind="prismatic", range=(-628.6, 0))
    return sliding_carriage


def stand_structure_body():
    notched_side_plate_1 = s3d.transform(notched_side_plate("notched_side_plate_1"), x=92.07, y=0.05, z=628.7)
    rear_upright = s3d.transform(block("rear_upright", 165.1, 19.05, 1219.2), x=0, y=295.32, z=628.7)
    base_plate = s3d.transform(block("base_plate", 609.6, 609.6, 19.05), x=0, y=0.05, z=9.57)
    notched_side_plate_2 = s3d.transform(notched_side_plate("notched_side_plate_2"), x=-92.08, y=0.05, z=628.7)
    fixed_shelf = s3d.transform(block("fixed_shelf", 406.4, 406.4, 19.05), x=0, y=-101.55, z=231.82)
    short_upright = s3d.transform(block("short_upright", 165.1, 19.05, 609.6), x=0, y=-111.08, z=933.5)
    return s3d.group(
        "stand_structure",
        notched_side_plate_1,
        rear_upright,
        base_plate,
        notched_side_plate_2,
        fixed_shelf,
        short_upright,
    )


def sliding_carriage_body(name):
    guide_rail_1 = s3d.transform(block(f"{name}_guide_rail_1", 19.05, 101.6, 609.6), x=60.33, y=-69.85, z=-304.8)
    sliding_shelf = s3d.transform(block(f"{name}_sliding_shelf", 152.4, 19.05, 609.6), x=0, y=-9.53, z=-304.8)
    bearing_piece = s3d.transform(guide_bearing(f"{name}_guide_bearing"), x=0, y=-69.85, z=-498.48)
    guide_rail_2 = s3d.transform(block(f"{name}_guide_rail_2", 19.05, 101.6, 609.6), x=-60.32, y=-69.85, z=-304.8)
    return s3d.group(name, guide_rail_1, sliding_shelf, bearing_piece, guide_rail_2)


def notched_side_plate(name, thickness=19.05, width=609.6, height=1219.2):
    half_w = width / 2
    half_h = height / 2
    notch_height = height / 3
    notch_back = width / 6
    upper_edge = -width / 3
    profile = s3d.poly(
        [
            (-half_h, upper_edge),
            (-half_h, half_w),
            (half_h, half_w),
            (half_h, -half_w),
            (notch_height, -half_w),
            (notch_height, notch_back),
            (0, notch_back),
            (0, upper_edge),
        ]
    )
    plate = s3d.extrude(name, profile, thickness, both=True)
    return s3d.at(plate, ry=90)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def guide_bearing(name, width=101.6, thickness=19.05, bore_d=50.8):
    plate = s3d.extrude(name, s3d.rect(width, width), thickness, both=True)
    s3d.hole(plate, bore_d)
    return plate
