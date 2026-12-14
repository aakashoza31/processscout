import sand3d as s3d
import math


def rotary_platform():
    pivot = pivot_body()
    plate = spinning_plate(pivot, "plate", x=-19.6, y=29.57, z=12.73)
    return s3d.assembly("rotary_platform", pivot, plate)


def spinning_plate(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    plate = s3d.at(plate_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", plate, frame, kind="continuous")
    return plate


def pivot_body():
    pivot_pin_piece = pivot_pin("pivot_pin_piece")
    pivot_pin_piece = s3d.transform(pivot_pin_piece, x=-19.6, y=29.57, z=12.73, rx=0, ry=0, rz=0)
    return s3d.group("pivot", pivot_pin_piece)


def plate_body(name):
    plate_piece = mounting_plate(f"{name}_piece")
    plate_piece = s3d.transform(plate_piece, x=19.61, y=-29.6, z=0, rx=0, ry=0, rz=0)
    return s3d.group(name, plate_piece)


def pivot_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(6.35), 25.4, both=True))


def mounting_plate(
    name, width=76.2, depth=72.05, thickness=25.4, corner=5.93, bore=6.35, rounding=3.175, bore_x=-19.61, bore_y=29.6
):
    plate = s3d.extrude(name, s3d.rect(width, depth, chamfer=corner), thickness, both=True)
    plate = s3d.at(plate, rz=-30)
    plate = mounting_bore(plate, bore, bore_x, bore_y)
    s3d.fillet(plate, rounding, edges="top")
    return plate


def mounting_bore(plate, diameter, x, y):
    return s3d.hole(plate, diameter, on=(x, y))
