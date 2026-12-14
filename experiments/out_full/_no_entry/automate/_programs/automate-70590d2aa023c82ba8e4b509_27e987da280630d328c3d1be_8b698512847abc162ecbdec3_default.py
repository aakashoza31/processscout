import sand3d as s3d


def hinged_plate_assembly():
    fixed_plate = fixed_plate_body()
    pivoting_plate = plate(fixed_plate, "pivoting_plate", x=10, y=-9, z=38.1, rx=90, ry=64.75, rz=90)
    return s3d.assembly("hinged_plate_assembly", fixed_plate, pivoting_plate)


def plate(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pivoting_plate = s3d.at(pivoting_plate_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", pivoting_plate, frame, kind="continuous")
    return pivoting_plate


def fixed_plate_body():
    hinge_plate_1 = s3d.transform(hinge_plate("hinge_plate_1"), x=5, y=-4.73, z=29.06, ry=64.75, rz=90)
    return s3d.group("fixed_plate", hinge_plate_1)


def pivoting_plate_body(name):
    piece = s3d.transform(hinge_plate(f"{name}_piece"), y=10, z=-15, rx=90, rz=90)
    return s3d.group(name, piece)


def hinge_plate(name, w=50, d=10, h=30, bore_d=10):
    plate = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    s3d.hole(plate, bore_d, on=s3d.local(plate, x=-10, y=0, z=0, rx=90))
    return plate
