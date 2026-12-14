import math
import sand3d as s3d


def linear_guide_assembly():
    part_c = part_c_body()
    sliding_carriage = carriage(part_c, "sliding_carriage", x=591.52, z=4.96, rx=-90)
    return s3d.assembly("linear_guide_assembly", part_c, sliding_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_carriage = s3d.at(sliding_carriage_body(f"{name}", "sliding_carriage_plate"), on=frame)
    s3d.joint(f"{name}_slide", sliding_carriage, frame, kind="prismatic", range=(-13.4, 13.4))
    return sliding_carriage


def part_c_body():
    mounting_plate_1 = s3d.transform(mounting_plate("mounting_plate_1"), x=-9.98, y=0, z=2.46, rx=0, ry=0, rz=0)
    mounting_plate_2 = s3d.transform(mounting_plate("mounting_plate_2"), x=-389.98, y=0, z=2.46, rx=0, ry=0, rz=0)
    linear_guide_rail_piece = s3d.transform(
        linear_guide_rail("linear_guide_rail"), x=0.02, y=0, z=55.55, rx=0, ry=0, rz=0
    )
    mounting_plate_3 = s3d.transform(mounting_plate("mounting_plate_3"), x=370.02, y=0, z=2.46, rx=0, ry=0, rz=0)
    sliding_carriage_plate_2 = s3d.transform(
        sliding_carriage_plate("sliding_carriage_plate_2"), x=-591.48, y=0, z=55.55, rx=0, ry=0, rz=90
    )
    return s3d.group(
        "part_c_body",
        mounting_plate_1,
        mounting_plate_2,
        linear_guide_rail_piece,
        mounting_plate_3,
        sliding_carriage_plate_2,
    )


def sliding_carriage_body(name, part="sliding_carriage_plate"):
    piece = s3d.transform(sliding_carriage_plate(f"{name}_piece"), x=0, y=-50.59, z=0, rx=0, ry=90, rz=-90)
    return s3d.group(name, piece)


def sliding_carriage_plate(name, width=134.13, thickness=5, height=101.18):
    half_w = width / 2
    half_h = height / 2
    outline = s3d.poly(
        [
            (-half_w, -half_h),
            (half_w, -half_h),
            (width * 0.43, height * 0.20),
            (0, half_h),
            (-width * 0.43, height * 0.20),
        ],
        fillet=7,
    )
    plate = s3d.extrude(name, outline, thickness, both=True)
    return s3d.at(plate, rx=90)


def mounting_plate(name):
    return s3d.extrude(name, s3d.rect(350.0, 110.0), 5.0, both=True)


def linear_guide_rail(name, length=1178, width=134.13, height=101.18):
    half_w = width / 2
    half_h = height / 2
    top_w = width * 0.62
    radius = height * 0.09
    section = s3d.poly(
        [(half_h, -half_w), (half_h, half_w), (-half_h, top_w / 2), (-half_h, -top_w / 2)],
        fillet=radius,
    )
    rail = s3d.extrude(name, section, length, both=True)
    return s3d.at(rail, ry=90)
