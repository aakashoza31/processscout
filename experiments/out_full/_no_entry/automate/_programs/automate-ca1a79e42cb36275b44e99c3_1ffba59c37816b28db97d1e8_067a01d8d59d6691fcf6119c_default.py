import sand3d as s3d
import math


def curved_rack():
    part_c = part_c_body()
    left_spindle = axle(part_c, "left_spindle", x=139.69, y=-82.3, z=25.44, rx=-90, ry=79.96, rz=90)
    right_spindle = axle(part_c, "right_spindle", x=-139.71, y=82.39, z=190.07, ry=90)
    return s3d.assembly("curved_rack", part_c, left_spindle, right_spindle)


def axle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    spindle = s3d.at(spindle_body(f"{name}_spindle"), on=frame)
    s3d.joint(f"{name}_spin", spindle, frame, kind="continuous")
    return spindle


def part_c_body():
    mounting_panel_1 = s3d.transform(mounting_panel("mounting_panel_1"), x=-124.23, y=-6.1, z=25.44)
    bearing_block_1 = s3d.transform(bearing_block("bearing_block_1"), x=-0.01, y=-82.3, z=25.44)
    mounting_panel_2 = s3d.transform(mounting_panel("mounting_panel_2"), x=-128.36, y=82.39, z=266.27, rx=90)
    curved_bracket_1 = s3d.transform(curved_bracket("curved_bracket_1"), x=26.66, y=-3.13, z=110.93)
    cross_plate_1 = s3d.transform(cross_plate("cross_plate_1"), x=-0.01, y=-98.18, z=25.44, rx=90)
    mounting_panel_3 = s3d.transform(mounting_panel("mounting_panel_3"), x=125.26, y=-6.1, z=25.44)
    cross_plate_2 = s3d.transform(cross_plate("cross_plate_2"), x=-0.01, y=82.39, z=205.95)
    mounting_panel_4 = s3d.transform(mounting_panel("mounting_panel_4"), x=127.06, y=82.39, z=266.27, rx=90)
    bearing_block_2 = s3d.transform(bearing_block("bearing_block_2"), x=-0.01, y=82.39, z=190.07)
    curved_bracket_2 = s3d.transform(curved_bracket("curved_bracket_2"), x=-26.68, y=-3.13, z=110.93)
    return s3d.group(
        "part_c_body",
        mounting_panel_1,
        bearing_block_1,
        mounting_panel_2,
        curved_bracket_1,
        cross_plate_1,
        mounting_panel_3,
        cross_plate_2,
        mounting_panel_4,
        bearing_block_2,
        curved_bracket_2,
    )


def spindle_body(name):
    piece = s3d.transform(spindle(f"{name}_piece"), z=139.7, ry=90)
    return s3d.group(name, piece)


def mounting_panel(name, thickness=2.54, length=203.2, height=50.8):
    panel = s3d.extrude(name, s3d.rect(thickness, length), height, both=True)
    s3d.hole(panel, 6.35, on=s3d.Frame((0, -76.2, 0), normal=(1, 0, 0), up=(0, 0, 1)))
    return panel


def bearing_block(name, w=25.4, bore_d=6.35):
    block = s3d.extrude(name, s3d.rect(w, w), w, both=True)
    s3d.hole(block, bore_d, on=s3d.bbox(block, "+X"))
    return block


def curved_bracket(
    name,
    thickness=2.54,
    inner_radius=171.45,
    slot_inner=180.975,
    slot_outer=187.325,
    outer_radius=196.85,
    width=196.44,
    height=196.38,
    eccentricity=6.35,
    outer_shift=0.31,
    end_margin=12.7,
):
    cy = -width / 2
    cz = height / 2
    oy = cy - outer_shift
    oz = cz - eccentricity
    bottom = -height / 2
    a0 = math.degrees(math.asin((bottom - oz) / outer_radius))
    a1 = math.degrees(math.asin((cz - oz) / outer_radius))
    bottom_y = oy + math.sqrt(outer_radius**2 - (bottom - oz) ** 2)
    top_y = oy + math.sqrt(outer_radius**2 - (cz - oz) ** 2)
    outline = s3d.poly(
        [
            (cy, bottom),
            (bottom_y, bottom),
            s3d.arc(center=(oy, oz), r=outer_radius, start=a0, end=a1),
            (cy + inner_radius, cz),
            s3d.arc(center=(cy, cz), r=inner_radius, start=0, end=-90),
            (cy, bottom),
        ]
    )
    plate = s3d.extrude(name, outline, thickness, both=True)
    plate = curved_slot(plate, cy, cz, (slot_inner + slot_outer) / 2, slot_outer - slot_inner, end_margin)
    return s3d.at(plate, rx=90, rz=90)


def curved_slot(plate, cy, cz, r, width, margin):
    angle = math.degrees(math.asin(margin / r))
    path = s3d.arc(center=(cy, cz), r=r, start=-90 + angle, end=-angle)
    return s3d.pocket(plate, s3d.stroke(path, width))


def cross_plate(name):
    return s3d.extrude(name, s3d.rect(50.8, 25.4), 6.35, both=True)


def spindle(name):
    return s3d.at(s3d.extrude(name, s3d.circle(6.35), 279.4, both=True), ry=90)
