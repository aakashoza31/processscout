import sand3d as s3d
import math


def book_stand():
    base = base_body()
    height_adjuster = height_adjustment(base, "height_adjuster", x=43.4, y=17.78, z=63.5, ry=-90)
    pivot_pin_carriage = pivot(base, "pivot_pin_carriage", x=1.34, y=-38.1, z=25.4, ry=-90)
    book_rest = rest(pivot_pin_carriage, "book_rest", rz=-141.7)
    return s3d.assembly("book_stand", base, height_adjuster, pivot_pin_carriage, book_rest)


def height_adjustment(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    height_adjuster = s3d.at(height_adjuster_body(f"{name}"), on=frame)
    return s3d.joint(f"{name}_slide", height_adjuster, frame, kind="prismatic", range=(-9.9, 9.9))


def pivot(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pivot_pin_carriage = s3d.at(pivot_pin_carriage_body(f"{name}"), on=frame)
    return s3d.joint(f"{name}_slide", pivot_pin_carriage, frame, kind="prismatic", range=(-0.8, 5.6))


def rest(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    book_rest = s3d.at(book_rest_body(f"{name}"), on=frame)
    return s3d.joint(f"{name}_spin", book_rest, frame, kind="continuous")


def base_body():
    stand_base_piece = stand_base("stand_base_piece")
    stand_base_piece = s3d.transform(stand_base_piece, x=-1.05, y=0, z=6.35, rx=0, ry=0, rz=0)
    side_support_1 = side_support("side_support_1")
    side_support_1 = s3d.transform(side_support_1, x=-42.33, y=-25.4, z=42.12, rx=0, ry=0, rz=180)
    side_support_2 = side_support("side_support_2")
    side_support_2 = s3d.transform(side_support_2, x=40.22, y=-25.4, z=42.12, rx=0, ry=0, rz=180)
    return s3d.group("base_body", stand_base_piece, side_support_1, side_support_2)


def height_adjuster_body(name):
    height_adjuster_piece = height_adjustment_bar(f"{name}_piece")
    height_adjuster_piece = s3d.transform(height_adjuster_piece, x=0, y=0, z=43.37, rx=0, ry=0, rz=0)
    return s3d.group(name, height_adjuster_piece)


def pivot_pin_carriage_body(name):
    pivot_pin_carriage_piece = pivot_pin(f"{name}_piece")
    pivot_pin_carriage_piece = s3d.transform(pivot_pin_carriage_piece, x=0, y=0, z=0, rx=0, ry=0, rz=0)
    return s3d.group(name, pivot_pin_carriage_piece)


def book_rest_body(name):
    book_rest_piece = book_support_arm(f"{name}_piece")
    book_rest_piece = s3d.transform(book_rest_piece, x=-63.5, y=0, z=0, rx=0, ry=-90, rz=-90)
    return s3d.group(name, book_rest_piece)


def height_adjustment_bar(name, width=6.35, depth=5.5, height=99.06):
    bar = s3d.extrude(name, s3d.polygon(6, width), height, both=True)
    return bar


def book_support_arm(name, width=12.7, length=152.4, height=19.05, bore_d=6.4):
    arm = s3d.extrude(name, s3d.rect(width, length), height, both=True)
    shoulder = s3d.at(s3d.box("shoulder", width, 19.05, height / 2), y=-53.975)
    s3d.cut(arm, shoulder)
    s3d.hole(arm, bore_d, on=s3d.Frame((0, 63.5, 0), normal=(1, 0, 0)))
    return arm


def stand_base(name):
    return s3d.extrude(name, s3d.rect(76.2, 177.8), 12.7, both=True)


def side_support(name, t=6.35, length=127, height=84.22, hole_d=6.35, shaft_d=10.16):
    profile = s3d.poly([(height / 2, -length / 2), (-height / 2, -length / 2), (height / 2, length / 2)])
    plate = s3d.at(s3d.extrude(name, profile, t, both=True), ry=90)
    face = plate.face("+X")
    points = [(-50.8, 8.69), (-43.18, 21.39), (-50.8, -16.71), (12.7, -16.71)]
    s3d.hole(plate, hole_d, on=[face.move(x=y, y=z) for y, z in points])
    return plate


def pivot_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(6.35), 82.55, both=True))
