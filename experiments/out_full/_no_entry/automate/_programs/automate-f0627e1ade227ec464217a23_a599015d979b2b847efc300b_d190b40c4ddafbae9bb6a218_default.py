import math
import sand3d as s3d


def part_b_assembly():
    frame_ = frame_body()
    left_pin_carriage = pin_carriage(frame_, "left_pin_carriage", x=44.43, y=-376.59, z=93.11, rx=90, ry=30, rz=90)
    top_pin_carriage = pin_carriage(frame_, "top_pin_carriage", x=44.43, y=-0.04, z=745.3, rx=90, ry=-30, rz=90)
    right_pin_carriage = pin_carriage(frame_, "right_pin_carriage", x=44.43, y=376.5, z=93.11, ry=90)
    return s3d.assembly("part_b_assembly", frame_, left_pin_carriage, top_pin_carriage, right_pin_carriage)


def pin_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage = s3d.at(pin_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", carriage, frame, kind="prismatic", range=(-8.9, 8.9))
    s3d.joint(f"{name}_spin", carriage, frame, kind="continuous")
    return carriage


def frame_body():
    frame_member_1 = s3d.transform(frame_member("frame_member_1"), x=-0.02, y=208.39, z=430.85, rx=-60, ry=0, rz=0)
    frame_member_2 = s3d.transform(frame_member("frame_member_2"), x=-0.02, y=-208.48, z=430.85, rx=60, ry=0, rz=0)
    frame_member_3 = s3d.transform(frame_member("frame_member_3"), x=-0.02, y=-0.04, z=69.83, rx=180, ry=0, rz=0)
    return s3d.group("frame", frame_member_1, frame_member_2, frame_member_3)


def pin_carriage_body(name):
    piece = s3d.transform(pivot_pin(f"{name}_piece"), x=0, y=0, z=-44.45, rx=0, ry=90, rz=0)
    return s3d.group(name, piece)


def pivot_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(25.4), 88.9, both=True), ry=90)


def frame_member(name, w=88.9, length=914.4, h=139.7, tongue=25.4, end_angle=60, bore_d=25.4):
    run = h / math.tan(math.radians(end_angle))
    half = length / 2
    center = end_strip(name, tongue, -half + run, half - run, h, run)
    cheek_w = (w - tongue) / 2
    cheek = end_strip("cheek", cheek_w, -half + run, half - run, h, -run)
    cheek = s3d.at(cheek, x=(w + tongue) / 4)
    other = s3d.transform(s3d.copy(cheek), mirror="x")
    part = s3d.join(center, cheek, other)
    cross_bores(part, bore_d, half - run, -h / 6)
    return part


def end_strip(name, width, low, high, h, run):
    profile = s3d.poly([(low, h / 2), (high, h / 2), (high + run, -h / 2), (low + run, -h / 2)])
    return s3d.at(s3d.extrude(name, profile, width, both=True), rx=90, rz=90)


def cross_bores(part, diameter, pitch_half, z):
    frame = s3d.Frame((0, 0, z), normal=(1, 0, 0), up=(0, 0, 1))
    return s3d.hole(part, diameter, on=s3d.grid(2, 1, 2 * pitch_half, on=frame))
