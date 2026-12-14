import sand3d as s3d


def swivel_pillar_stand():
    pedestal = pedestal_body()
    rotating_boom = pivot_arm(pedestal, "rotating_boom", x=-28.22, y=-0.01, z=139.72)
    return s3d.assembly("swivel_pillar_stand", pedestal, rotating_boom)


def pivot_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    arm_body = s3d.at(rotating_boom_body(name), on=frame)
    s3d.joint(f"{name}_spin", arm_body, frame, kind="continuous")
    return arm_body


def pedestal_body():
    mounting_plate_piece = s3d.transform(mounting_plate("mounting_plate_piece"), x=-28.22, y=-0.01, z=6.37, rz=-13.09)
    support_column_piece = s3d.transform(support_column("support_column_piece"), x=-28.22, y=-0.01, z=76.22)
    return s3d.group("pedestal", mounting_plate_piece, support_column_piece)


def rotating_boom_body(name):
    piece = s3d.transform(arm(f"{name}_piece"), x=47.75, y=-0.18, z=0, rx=180)
    return s3d.group(name, piece)


def arm(name, length=135.87, width=38.53, thickness=25.4, bore_d=27.56):
    ob = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    s3d.hole(ob, bore_d, on=s3d.local(ob, x=-47.75, y=-0.18, z=0))
    return ob


def mounting_plate(name):
    return s3d.extrude(name, s3d.rect(105.95, 67.53), 12.7, both=True)


def support_column(name):
    return s3d.at(s3d.extrude(name, s3d.circle(27.56), 127.0, both=True))
