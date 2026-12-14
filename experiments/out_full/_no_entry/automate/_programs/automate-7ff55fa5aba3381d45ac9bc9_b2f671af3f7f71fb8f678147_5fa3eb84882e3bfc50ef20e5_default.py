import sand3d as s3d


def roller_assembly():
    fixed_roller = fixed_roller_body()
    pivoting_arm = crank_arm(fixed_roller, "pivoting_arm", x=-14.62, y=0.01, z=67.06, rx=90, ry=22.8)
    return s3d.assembly("roller_assembly", fixed_roller, pivoting_arm)


def crank_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    arm = s3d.at(pivoting_arm_body(name), on=frame)
    s3d.joint(f"{name}_spin", arm, frame, kind="continuous")
    return arm


def fixed_roller_body():
    roller_1 = s3d.transform(roller("roller_1"), x=7.87, y=-19.8, z=67.06, rx=0, ry=0, rz=0)
    return s3d.group("fixed_roller", roller_1)


def pivoting_arm_body(name):
    plate_piece = s3d.transform(
        mounting_plate(f"{name}_mounting_plate"), x=19.76, y=16.64, z=-36.31, rx=0, ry=0, rz=-14.54
    )
    roller_piece = s3d.transform(roller(f"{name}_roller"), x=0, y=-22.49, z=-19.81, rx=90, ry=0, rz=-90)
    return s3d.group(name, plate_piece, roller_piece)


def roller(name, diameter=70.71, length=39.62, bore_d=4.63, bore_length=25.4):
    body = s3d.extrude(name, s3d.circle(diameter), length, both=True)
    body = s3d.at(body, rx=90)
    s3d.hole(body, bore_d, depth=bore_length, on=s3d.bbox(body, "-Y").move(x=-22.49))
    return body


def mounting_plate(name):
    return s3d.extrude(name, s3d.rect(101.6, 63.5), 3.18, both=True)
