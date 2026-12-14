import sand3d as s3d


def double_trough():
    part_a = part_a_body()
    right_lower_pivot = pivot(part_a, "right_lower_pivot", x=279.4, y=60.35, z=38.15, rx=180, rz=-180)
    left_lower_pivot = pivot(part_a, "left_lower_pivot", x=-279.4, y=60.35, z=38.15)
    left_upper_pivot = pivot(part_a, "left_upper_pivot", x=-279.4, y=174.65, z=146.1)
    right_upper_pivot = pivot(part_a, "right_upper_pivot", x=279.4, y=174.65, z=146.1, rx=180, rz=-180)
    return s3d.assembly(
        "double_trough", part_a, right_lower_pivot, left_lower_pivot, left_upper_pivot, right_upper_pivot
    )


def pivot(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pivot_piece = s3d.at(pivot_body(name), on=frame)
    s3d.joint(f"{name}_spin", pivot_piece, frame, kind="continuous")
    return pivot_piece


def part_a_body():
    flanged_side_panel_1 = s3d.transform(flanged_side_panel("flanged_side_panel_1"), y=181, z=209.6, rx=90)
    trough_floor_1 = s3d.transform(block("trough_floor_1", 914.4, 254, 6.35), y=-60.3, z=98.47)
    trough_sidewall_1 = s3d.transform(block("trough_sidewall_1", 914.4, 101.6, 12.7), y=-180.95, z=152.45, rx=90)
    flanged_side_panel_2 = s3d.transform(flanged_side_panel("flanged_side_panel_2"), y=66.7, z=101.65, rx=90)
    trough_sidewall_2 = s3d.transform(block("trough_sidewall_2", 914.4, 101.6, 12.7), y=-66.65, z=260.4, rx=90)
    trough_floor_2 = s3d.transform(block("trough_floor_2", 914.4, 254, 6.35), y=54, z=206.42)
    return s3d.group(
        "part_a_body",
        flanged_side_panel_1,
        trough_floor_1,
        trough_sidewall_1,
        flanged_side_panel_2,
        trough_sidewall_2,
        trough_floor_2,
    )


def pivot_body(name):
    piece = s3d.transform(block(f"{name}_piece", 101.6, 76.2, 6.35), x=-3.17, y=-50.8, rx=90, rz=90)
    return s3d.group(name, piece)


def flanged_side_panel(name, length=914.4, width=203.2, thickness=12.7):
    plate = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    relief_w = width * 0.17
    end_w = length * 0.08
    notch = s3d.extrude("end_relief", s3d.rect(end_w, relief_w), thickness / 2, both=True)
    left = s3d.at(s3d.copy(notch), x=-length / 2 + end_w / 2, y=-width / 2 + relief_w / 2, z=-thickness / 4)
    right = s3d.transform(s3d.copy(left), mirror="x")
    s3d.cut(plate, left, right)
    groove_w = thickness / 6
    groove = s3d.extrude("long_groove", s3d.rect(length, groove_w), thickness / 8)
    groove = s3d.at(groove, x=0, y=-width / 2 + width * 0.47, z=thickness / 2 - thickness / 16)
    s3d.cut(plate, groove)
    cross = s3d.extrude("cross_groove", s3d.rect(end_w * 0.65, width * 0.19), thickness / 10)
    cross_a = s3d.at(
        s3d.copy(cross), x=-length / 2 + end_w * 0.8, y=-width / 2 + width * 0.47, z=thickness / 2 - thickness / 20
    )
    cross_b = s3d.transform(s3d.copy(cross_a), mirror="x")
    s3d.cut(plate, cross_a, cross_b)
    return plate


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)
