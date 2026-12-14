import sand3d as s3d


def adjustable_mount():
    part_a = part_a_body()
    left_support = mounting_bracket(part_a, "left_support")
    right_support = mounting_bracket(
        part_a, "right_support", side=-1, piece_rz=-90, piece_x=0, piece_y=28.58, range=(0, 149.6)
    )
    return s3d.assembly("adjustable_mount", part_a, left_support, right_support)


def mounting_bracket(parent, name, side=1, piece_x=-38.1, piece_y=0, piece_rz=0, range=(0, 141.6)):
    frame = s3d.local(
        parent, x=75.52 * side, y=-5.44, z=101.64, rx=-45 + 45 * side, ry=-45 - 45 * side, rz=-45 + 45 * side
    )
    support = s3d.at(support_body(f"{name}", x=piece_x, y=piece_y, rz=piece_rz), on=frame)
    s3d.joint(f"{name}_slide", support, frame, kind="prismatic", range=range)
    return support


def part_a_body():
    mounting_plate_1 = s3d.transform(mounting_plate("mounting_plate_1"), x=-0.04, y=-5.44, z=101.64, rx=90)
    mounting_plate_2 = s3d.transform(mounting_plate("mounting_plate_2"), x=7.99, y=33.93, z=145.97)
    return s3d.group("part_a_body", mounting_plate_1, mounting_plate_2)


def support_body(name, x=-38.1, y=0, rz=0):
    support_piece = s3d.transform(support_plate(f"{name}_piece"), x=x, y=y, ry=90, rz=rz)
    return s3d.group(name, support_piece)


def mounting_plate(name, w=151.13, t=19.05, h=76.2, bore_d=25.4, opening=25.4, bore_x=-45.98, opening_x=28.49):
    plate = s3d.extrude(name, s3d.rect(w, t), h, both=True)
    s3d.hole(plate, bore_d, on=s3d.local(plate, x=bore_x, z=0, rx=90))
    window = s3d.at(
        s3d.extrude("window", s3d.rect(opening, opening), t + 2, both=True), x=opening_x + opening / 2, z=0, rx=90
    )
    s3d.cut(plate, window)
    return plate


def support_plate(name, width=19.05, length=76.2, height=127):
    plate = s3d.extrude(name, s3d.rect(width, length), height, both=True)
    side_groove(plate, width, length)
    return plate


def side_groove(plate, width, length):
    groove_frame = s3d.Frame(origin=(-width / 2, 0, width + width / 2), normal=(-1, 0, 0), up=(0, 0, 1))
    return s3d.pocket(plate, s3d.rect(length, width), depth=width / 2, on=groove_frame)
