import sand3d as s3d


def adjustable_plate_mount():
    lower_plate = lower_plate_body()
    upper_plate = plate(lower_plate, "upper_plate", x=0.59, y=-0.51, z=44.98)
    return s3d.assembly("adjustable_plate_mount", lower_plate, upper_plate)


def plate(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    frame_2 = frame.move(x=-70.74, y=25.26)
    upper_plate = s3d.at(upper_plate_body(name), on=frame_2)
    s3d.joint(f"{name}_slide", upper_plate, frame, kind="prismatic", range=(-35, 0))
    s3d.joint(f"{name}_spin", upper_plate, frame_2, kind="continuous")
    return upper_plate


def lower_plate_body():
    mounting_plate_1 = mounting_plate("lower_plate_piece")
    mounting_plate_1 = s3d.transform(mounting_plate_1, x=-0.04, y=0.04, z=4.98, rz=0.24)
    return s3d.group("lower_plate", mounting_plate_1)


def upper_plate_body(name):
    upper_plate_piece = mounting_plate(f"{name}_piece")
    upper_plate_piece = s3d.transform(upper_plate_piece, x=70, y=-25, z=-5)
    return s3d.group(name, upper_plate_piece)


def mounting_plate(name, w=200, d=100, t=10, bore_d=15):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(plate, bore_d, on=(-70, 25))
    s3d.fillet(plate, 5, edges="top")
    return plate
