import math

import sand3d as s3d


def frame_member_alone():
    b0 = frame_member_body()
    return s3d.assembly("frame_member_alone", b0)


def frame_member_body():
    return s3d.group(
        "frame_member_body",
        s3d.transform(frame_member("frame_member"), x=0, y=0, z=69.85, rx=0, ry=0, rz=0),
    )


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
