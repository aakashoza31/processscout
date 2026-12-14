import math
import sand3d as s3d


def folding_stand():
    part_a = part_a_body()
    left_support = stand_leg(part_a, "left_support", x=294.68, y=-91.27, z=482.5)
    right_support = stand_leg(
        part_a, "right_support", x=-228.27, y=187.34, z=482.5, rz=90, piece_rz=0, piece_x=-109.01, piece_y=48.99
    )
    return s3d.assembly("folding_stand", part_a, left_support, right_support)


def stand_leg(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, piece_x=-85.03, piece_y=-14.39, piece_rz=-30.17):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    support = s3d.at(support_body(name, x=piece_x, y=piece_y, rz=piece_rz), on=frame)
    s3d.joint(f"{name}_spin", support, frame, kind="continuous")
    return support


def support_body(name, x=-85.03, y=-14.39, rz=-30.17):
    piece = s3d.transform(frame_member(f"{name}_piece"), x=x, y=y, z=-230.32, rz=rz)
    return s3d.group(name, piece)


def part_a_body():
    piece_1 = s3d.transform(frame_member("frame_member_1"), x=245.69, y=-200.28, z=252.18, rz=90)
    piece_2 = s3d.transform(frame_member("frame_member_2"), x=-313.41, y=173.59, z=252.18, rz=-30.6)
    piece_4 = s3d.transform(frame_member("frame_member_4"), x=-213.5, y=157.8, z=252.18, rz=-150.38)
    piece_6 = s3d.transform(frame_member("frame_member_6"), x=313.89, y=-119.16, z=230.75, rz=-150.38)
    return s3d.group("part_a_body", piece_1, piece_2, piece_4, piece_6)


def frame_member(name, width=313.19, depth=240.55, height=461.45, plate_t=5, rod_d=12):
    top = height / 2 - plate_t
    a = (73, depth / 2 - rod_d / 2, top)
    c = (106, -48, top)
    plate = s3d.at(
        s3d.extrude(name, s3d.poly([(a[0], a[1]), (width / 2, -85), (c[0], c[1]), (67, 55)]), plate_t),
        z=top,
    )
    brace = bent_brace("brace", a, c, width, depth, height, rod_d)
    return s3d.join(plate, brace)


def bent_brace(name, a, c, width, depth, height, diameter):
    path = [
        a,
        (-width / 2 + diameter / 2, -85, -height / 2 + 22),
        (-140, -depth / 2 + diameter / 2, -height / 2 + diameter / 2),
        c,
    ]
    return s3d.wire(name, path, diameter, fillet=diameter)
