import sand3d as s3d


def sliding_fence():
    part_c = part_c_body()
    fence_carriage = carriage(part_c, "fence_carriage", x=160.23, y=55.54, z=9.52, ry=90)
    return s3d.assembly("sliding_fence", part_c, fence_carriage, part_c=part_c, fence_carriage=fence_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage_body = s3d.at(fence_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", carriage_body, frame, kind="prismatic", range=(-128.5, 112.8))
    return carriage_body


def part_c_body():
    rail_piece = s3d.transform(block("part_c_body_back_guide_rail", 546.1, 19.05, 57.15), x=-0.02, y=65.06, z=38.1)
    plate_piece = s3d.transform(block("part_c_body_table_base_plate", 546.1, 139.7, 9.53), x=-0.02, y=4.74, z=4.76)
    return s3d.group("part_c_body", rail_piece, plate_piece)


def fence_carriage_body(name):
    spacer_piece = s3d.transform(block(f"{name}_mounting_spacer", 63.5, 9.53, 9.53), x=4.76, y=-125.41, z=-31.75, ry=90)
    fence_piece = s3d.transform(upright_fence(f"{name}_upright_fence"), x=-73.03, y=-65.09, z=-152.4, ry=-90)
    foot_piece = s3d.transform(fence_foot_plate(f"{name}_fence_foot_plate"), x=-4.76, y=-65.09, z=-152.4, ry=-90)
    return s3d.group(name, spacer_piece, fence_piece, foot_piece)


def block(name, sx=546.1, sy=19.05, sz=57.15):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def upright_fence(name, length=304.8, thickness=19.05, height=127):
    bevel = height / 10
    profile = s3d.poly(
        [
            (-length / 2, -height / 2),
            (length / 2, -height / 2),
            (length / 2, height / 2 - bevel),
            (length / 2 - bevel, height / 2),
            (-length / 2 + bevel, height / 2),
            (-length / 2, height / 2 - bevel),
        ]
    )
    board = s3d.extrude(name, profile, thickness, both=True)
    return s3d.at(board, rx=90)


def fence_foot_plate(name, length=304.8, width=130.18, thickness=9.53):
    step = 9.53
    profile = s3d.poly(
        [
            (-length / 2, -width / 2),
            (length / 2 - step, -width / 2),
            (length / 2 - step, -width / 2 + step),
            (length / 2, -width / 2 + step),
            (length / 2, width / 2),
            (-length / 2, width / 2),
        ]
    )
    return s3d.extrude(name, profile, thickness, both=True)
