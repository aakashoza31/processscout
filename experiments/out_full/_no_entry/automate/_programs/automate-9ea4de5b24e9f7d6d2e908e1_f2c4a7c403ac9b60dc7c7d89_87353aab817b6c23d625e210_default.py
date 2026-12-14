import math
import sand3d as s3d


def pivot_handle():
    fixed_handle = fixed_handle_body()
    pivoting_handle = handle(fixed_handle, "pivoting_handle", x=-0.05, y=0.02, z=13.48, rx=90)
    return s3d.assembly("pivot_handle", fixed_handle, pivoting_handle)


def handle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pivoting_handle = s3d.at(pivoting_handle_body(name), on=frame)
    s3d.joint(f"{name}_spin", pivoting_handle, frame, kind="continuous")
    return pivoting_handle


def fixed_handle_body():
    stepped_handle_1 = stepped_handle("stepped_handle_1")
    stepped_handle_1 = s3d.transform(stepped_handle_1, x=-0.05, y=-37.48, z=13.48, rx=0, ry=0, rz=0)
    return s3d.group("fixed_handle", stepped_handle_1)


def pivoting_handle_body(name):
    piece = stepped_handle(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=0, z=-37.5, rx=90, ry=0, rz=0)
    return s3d.group(name, piece)


def stepped_handle(
    name, body_d=25, body_l=43.2, neck_d=14.74, neck_l=3.78, stem_d=20, stem_l=24.21, bore_d=6, bore_l=17.2
):
    body = s3d.at(s3d.extrude("body", s3d.circle(body_d), body_l, both=True), y=-15.9, rx=90)
    neck = s3d.at(s3d.extrude("neck", s3d.circle(neck_d), neck_l, both=True), y=10.24, rx=90)
    stem = s3d.at(s3d.extrude("stem", s3d.circle(stem_d), stem_l, both=True), y=25.4, rx=90)
    lower = s3d.at(s3d.cone("lower_transition", neck_d, 5.68, d2=body_d), y=7.03 + 2.84, rx=90)
    upper = s3d.at(s3d.cone("upper_transition", neck_d, 4.96, d2=stem_d), y=12.71 + 2.48, rx=90)
    part = s3d.join(body, neck, stem, lower, upper)
    bore = s3d.at(s3d.extrude("bore", s3d.circle(bore_d), bore_l, both=True), y=28.9, rx=90)
    point = s3d.at(s3d.cone("drill_point", bore_d, 1.8), y=20.3, rx=90)
    s3d.cut(part, bore, point)
    return part
