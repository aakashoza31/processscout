import math
import sand3d as s3d


def bushing_mount():
    bushing_base = bushing_base_body()
    plate_carriage = carriage(bushing_base, "plate_carriage", y=-0.05, z=14)
    return s3d.assembly("bushing_mount", bushing_base, plate_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    plate_carriage = s3d.at(plate_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", plate_carriage, frame, kind="prismatic", range=(-1.4, 1.4))
    return plate_carriage


def bushing_base_body():
    flanged_bushing_piece = flanged_bushing("bushing_base_piece")
    flanged_bushing_piece = s3d.transform(flanged_bushing_piece, x=0, y=-0.05, z=7, rx=0, ry=0, rz=0)
    return s3d.group("bushing_base", flanged_bushing_piece)


def plate_carriage_body(name):
    mounting_plate_piece = mounting_plate(f"{name}_piece")
    mounting_plate_piece = s3d.transform(mounting_plate_piece, x=0, y=0, z=-7, rx=0, ry=0, rz=0)
    return s3d.group(name, mounting_plate_piece)


def flanged_bushing(name, bore_d=17.33, body_d=43, body_h=11.95, flange_d=50.1, flange_h=2.05):
    total_h = body_h + flange_h
    flange_z = -total_h / 2
    body_z = flange_z + flange_h
    flange = s3d.at(s3d.cylinder("flange", flange_d, flange_h), z=flange_z)
    body = s3d.at(s3d.cylinder("body", body_d, body_h), z=body_z)
    part = s3d.join(flange, body)
    part = s3d.hole(part, bore_d)
    return part


def mounting_plate(name, width=100, depth=100, thickness=14, bore_d=43, counterbore_d=50.1, counterbore_depth=2.05):
    plate = s3d.extrude(name, s3d.rect(width, depth), thickness, both=True)
    s3d.hole(plate, bore_d, on=plate.face("top"))
    s3d.hole(plate, counterbore_d, depth=counterbore_depth, on=plate.face("bottom"))
    return plate
