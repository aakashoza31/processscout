import sand3d as s3d


def rod_braced_enclosure():
    part_a = part_a_body()
    front_left_rod = rod(part_a, "front_left_rod", x=-92.08, y=102.45, z=58.91, rx=90, ry=-86.56)
    rear_right_rod = rod(part_a, "rear_right_rod", x=49.92, y=102.45, z=200.91, rx=90)
    front_right_rod = rod(part_a, "front_right_rod", x=49.92, y=102.45, z=16.91, rx=-90, ry=0.72, rz=-180)
    rear_outer_rod = rod(part_a, "rear_outer_rod", x=91.92, y=102.45, z=158.91, rx=-90, ry=85.2, rz=-180)
    front_outer_rod = rod(part_a, "front_outer_rod", x=91.92, y=102.45, z=58.91, rx=-90, ry=86.99, rz=-180)
    rear_left_rod = rod(part_a, "rear_left_rod", x=-92.08, y=102.45, z=158.91, rx=90, ry=-89.78)
    rear_inner_rod = rod(part_a, "rear_inner_rod", x=-50.08, y=102.45, z=200.91, rx=90)
    front_inner_rod = rod(part_a, "front_inner_rod", x=-50.08, y=102.45, z=16.91, rx=-90, ry=1.57, rz=-180)
    return s3d.assembly(
        "rod_braced_enclosure",
        part_a,
        front_left_rod,
        rear_right_rod,
        front_right_rod,
        rear_outer_rod,
        front_outer_rod,
        rear_left_rod,
        rear_inner_rod,
        front_inner_rod,
    )


def rod(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rod = s3d.at(rod_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rod, frame, kind="continuous")
    return rod


def part_a_body():
    front_end_plate_piece = s3d.transform(
        front_end_plate("part_a_body_front_end_plate"), x=-0.08, y=-100.05, z=108.91, rx=90, rz=-90
    )
    side_wall_panel_1 = s3d.transform(
        block("part_a_body_side_wall_panel_1", 5, 200, 110), x=29.92, y=-0.05, z=26.16, ry=90
    )
    rear_end_plate_piece = s3d.transform(
        rear_end_plate("part_a_body_rear_end_plate"), x=-0.08, y=99.95, z=108.91, rx=90, rz=-90
    )
    part_e_1 = s3d.transform(part_e("part_a_body_part_e_1"), x=39.92, y=-117.55, z=108.66, ry=90, rz=180)
    bottom_panel_piece = s3d.transform(
        block("part_a_body_bottom_panel", 154, 200, 5), x=82.42, y=-0.05, z=108.66, ry=90
    )
    part_e_2 = s3d.transform(part_e("part_a_body_part_e_2"), x=39.92, y=117.45, z=108.66, ry=90)
    side_wall_panel_2 = s3d.transform(
        block("part_a_body_side_wall_panel_2", 5, 200, 110), x=-52.95, y=-0.05, z=150.83, ry=26.01
    )
    side_wall_panel_3 = s3d.transform(
        block("part_a_body_side_wall_panel_3", 5, 200, 110), x=-43.23, y=-0.05, z=71.14, ry=-15
    )
    side_wall_panel_4 = s3d.transform(
        block("part_a_body_side_wall_panel_4", 5, 200, 110), x=29.92, y=-0.05, z=191.66, ry=90
    )
    return s3d.group(
        "part_a_body",
        front_end_plate_piece,
        side_wall_panel_1,
        rear_end_plate_piece,
        part_e_1,
        bottom_panel_piece,
        part_e_2,
        side_wall_panel_2,
        side_wall_panel_3,
        side_wall_panel_4,
    )


def rod_body(name):
    piece = s3d.transform(corner_tie_rod(f"{name}_piece"), x=0, y=6, z=104, rx=90)
    return s3d.group(name, piece)


def front_end_plate(name, w=200, h=200, t=5):
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, h, r=25), t, both=True), ry=90)
    face = plate.face("+X")
    s3d.hole(plate, 55, on=face.move(y=5))
    s3d.hole(plate, 6, on=s3d.ring(8, 91, start=22.5, angle=315, on=face))
    return plate


def block(name, sx=5, sy=200, sz=110):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def rear_end_plate(name, side=200, thickness=5, bore_d=55, corner=25):
    plate = s3d.extrude(name, s3d.rect(side, side, r=corner), thickness, both=True)
    plate = s3d.at(plate, ry=90)
    s3d.hole(plate, bore_d, on=s3d.Frame((0, 0, 5), normal=(1, 0, 0), up=(0, 0, 1)))
    holes = [
        (-92.5, -42.5),
        (-92.5, 42.5),
        (92.5, -42.5),
        (92.5, 42.5),
        (-42.5, 92.5),
        (42.5, 92.5),
        (-42.5, -92.5),
        (42.5, -92.5),
    ]
    for y, z in holes:
        s3d.hole(plate, 7, on=s3d.Frame((0, y, z), normal=(1, 0, 0), up=(0, 0, 1)))
    return plate


def corner_tie_rod(name, shaft_d=8, length=208, spacing=12):
    radius = spacing / 2
    half = length / 2
    path = [
        (0, -half, -radius),
        (0, half, -radius),
        (0, half + radius, 0),
        (0, half, radius),
        (0, -half, radius),
        (0, -half - radius, 0),
    ]
    return s3d.wire(name, path, shaft_d, closed=True, fillet=radius)


def part_e(name, w=55, d=40, t=5, side=5, lower=10, upper=5):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    opening = s3d.extrude("opening", s3d.rect(w - 2 * side, d - lower - upper), t + 2, both=True)
    opening = s3d.at(opening, y=(lower - upper) / 2)
    s3d.cut(plate, opening)
    return plate
