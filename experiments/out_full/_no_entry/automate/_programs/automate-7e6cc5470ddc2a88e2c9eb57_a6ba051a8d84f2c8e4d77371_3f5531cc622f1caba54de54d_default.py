import math
import sand3d as s3d


def rotary_mount():
    part_a = part_a_body()
    upper_cam = cam(part_a, "upper_cam", x=3.45, y=1.98, z=25.87, rx=90)
    lower_cam = spinning_lower_cam(part_a, "lower_cam", x=-3.45, y=4.98, z=10.87, rx=-90)
    second_lower_cam = spinning_lower_cam(part_a, "second_lower_cam", x=-3.45, y=4.98, z=40.87, rx=-90)
    return s3d.assembly("rotary_mount", part_a, upper_cam, lower_cam, second_lower_cam)


def cam(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    upper_cam = s3d.at(upper_cam_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", upper_cam, frame, kind="continuous")
    return upper_cam


def spinning_lower_cam(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    lower_cam = s3d.at(lower_cam_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", lower_cam, frame, kind="continuous")
    return lower_cam


def part_a_body():
    part = s3d.transform(part_a("part_a_piece"), y=5.98, z=24.92)
    return s3d.group("part_a_body", part)


def upper_cam_body(name):
    piece = s3d.transform(small_cam(f"{name}_piece"), x=0, y=0, z=3, rx=-90, ry=0, rz=-90)
    return s3d.group(name, piece)


def lower_cam_body(name):
    piece = s3d.transform(large_cam(f"{name}_piece"), x=0, y=0, z=-6, rx=90, ry=0, rz=90)
    return s3d.group(name, piece)


def part_a(
    name,
    w=24.9,
    t=8,
    h=49.9,
    corner_r=4,
    large_d=15.6,
    middle_d=13.6,
    bore_d=3.3,
    pitch=30,
    offset_x=3.45,
    offset_z=0.95,
    skin=1,
):
    plate = s3d.extrude(name, s3d.rect(w, h, r=corner_r), t, both=True)
    plate = s3d.at(plate, rx=90)
    plate = recesses(plate, large_d, middle_d, pitch, offset_x, offset_z, t, skin)
    return cross_drill(plate, w, bore_d, pitch, offset_z)


def recesses(ob, large_d, middle_d, pitch, offset_x, offset_z, t, skin):
    face = s3d.Frame((0, -t / 2, 0), (0, -1, 0), up=(0, 0, 1))
    outer = s3d.grid(1, 2, py=pitch, on=face.move(x=-offset_x, y=offset_z))
    ob = s3d.hole(ob, large_d, depth=t - skin, on=outer)
    return s3d.hole(ob, middle_d, depth=t - skin, on=face.move(x=offset_x, y=offset_z))


def cross_drill(ob, w, d, pitch, offset_z):
    right = s3d.Frame((w / 2, 0, offset_z), (1, 0, 0), up=(0, 0, 1))
    ob = s3d.hole(ob, d, depth=w / 2, on=s3d.grid(1, 2, py=pitch, on=right))
    left = s3d.Frame((-w / 2, 0, offset_z), (-1, 0, 0))
    return s3d.hole(ob, d, depth=w / 2, on=left)


def small_cam(name, d=13.3, flange_l=6, stem_d=4, stem_l=12, bore_d=4.6, small_d=1):
    flange = s3d.at(s3d.extrude("flange", s3d.circle(d), flange_l, both=True), rx=90, y=6)
    stem = s3d.at(s3d.extrude("stem", s3d.circle(stem_d), stem_l, both=True), rx=90, y=-3)
    part = s3d.join(flange, stem)
    depth = flange_l * 0.375
    bores = s3d.at(s3d.extrude("bore", s3d.circle(bore_d), depth, both=True), rx=90, y=9 - depth / 2)
    bores = s3d.at(bores, on=s3d.grid(2, 1, 8, 0))
    s3d.cut(part, bores)
    little = s3d.at(s3d.extrude("small_bore", s3d.circle(small_d), depth, both=True), rx=90, y=9 - depth / 2, z=3.63)
    s3d.cut(part, little)
    return part


def large_cam(name, d=15, flange_l=6, shaft_d=4, shaft_l=12, bore_d=4.6, bore_pitch=9):
    flange = s3d.at(s3d.extrude("flange", s3d.circle(d), flange_l, both=True), y=6, rx=90)
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True), y=-3, rx=90)
    cam = s3d.join(flange, shaft)
    face = s3d.Frame((0, 9, 0), normal=(0, 1, 0))
    s3d.hole(cam, bore_d, on=s3d.grid(2, 1, bore_pitch, on=face), depth=2)
    return cam
