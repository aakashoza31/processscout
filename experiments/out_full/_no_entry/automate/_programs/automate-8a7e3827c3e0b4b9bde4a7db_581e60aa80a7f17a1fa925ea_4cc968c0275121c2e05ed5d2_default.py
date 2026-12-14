import sand3d as s3d
import math


def sliding_fixture():
    part_c = part_c_body()
    left_stop = stop(part_c, "left_stop")
    right_stop = stop(part_c, "right_stop", side=-1)
    return s3d.assembly("sliding_fixture", part_c, left_stop, right_stop)


def stop(parent, name, side=1):
    frame = s3d.local(parent, 72.99 * side, 0.04, 92.1, 0, 90, 270 - 90 * side)
    stop_body_ob = s3d.at(stop_body(f"{name}"), on=frame)
    s3d.joint(
        f"{name}_slide",
        stop_body_ob,
        s3d.local(parent, 72.99 * side, 0.04, 92.1, 0, 90, 180 if side == 1 else 0),
        kind="prismatic",
        range=(0, 136.5),
    )
    return stop_body_ob


def part_c_body():
    shaft_piece = s3d.transform(shaft("part_c_shaft"), x=-32.48, y=2.03, z=63.53, rx=90, ry=0, rz=0)
    base_plate_piece = s3d.transform(base_plate("part_c_base_plate"), x=-0.03, y=0.04, z=92.1, rx=90, ry=0, rz=180)
    slider_block_piece = s3d.transform(slider_block("part_c_slider_block"), x=40.05, y=2.13, z=92.1, rx=90, ry=0, rz=0)
    return s3d.group("part_c_body", shaft_piece, base_plate_piece, slider_block_piece)


def stop_body(name):
    piece = s3d.transform(end_stop(f"{name}_piece"), x=28.57, y=0, z=0, rx=0, ry=90, rz=180)
    return s3d.group(name, piece)


def end_stop(name, width=19.05, length=76.2, height=127):
    plate = s3d.extrude(name, s3d.rect(width, length), height, both=True)
    side_groove(plate, width, length)
    return plate


def shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(25.4), 76.2, both=True), rx=90)


def base_plate(name, width=146.05, thickness=19.05, height=76.2):
    bore_d = 25.4
    opening = 25.4
    bore_x = 32.45
    bore_z = 1.99
    opening_x = (-52.78 - 27.38) / 2
    opening_z = (-10.6 + 14.8) / 2
    plate = s3d.extrude(name, s3d.rect(width, height), thickness, both=True)
    plate = s3d.at(plate, rx=90)
    s3d.hole(plate, bore_d, on=s3d.Frame((bore_x, 0, bore_z), normal=(0, 1, 0)))
    square_tool = s3d.extrude("opening_tool", s3d.rect(opening, opening), thickness, both=True)
    square_tool = s3d.at(square_tool, x=opening_x, y=0, z=opening_z, rx=90)
    s3d.cut(plate, square_tool)
    return plate


def slider_block(name):
    return s3d.extrude(name, s3d.rect(25.4, 76.2), 25.4, both=True)


def side_groove(plate, width, length):
    groove_frame = s3d.Frame(origin=(-width / 2, 0, width + width / 2), normal=(-1, 0, 0), up=(0, 0, 1))
    return s3d.pocket(plate, s3d.rect(length, width), depth=width / 2, on=groove_frame)
