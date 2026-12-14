import sand3d as s3d


def twin_crank_linkage():
    pivot_support = pivot_support_body()
    drive_arm = drive_crank_arm(pivot_support, "drive_arm", x=8.42, y=-6.57, z=25.01, rx=180, rz=-180)
    idler_arm = idler_crank_arm(pivot_support, "idler_arm", x=8.42, y=-6.57, z=75.01, rz=102.08)
    return s3d.assembly("twin_crank_linkage", pivot_support, drive_arm, idler_arm)


def drive_crank_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    drive_arm = s3d.at(drive_arm_body(name), on=frame)
    s3d.joint(f"{name}_spin", drive_arm, frame, kind="continuous")
    return drive_arm


def idler_crank_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    idler_arm = s3d.at(idler_arm_body(name), on=frame)
    s3d.joint(f"{name}_spin", idler_arm, frame, kind="continuous")
    return idler_arm


def pivot_support_body():
    pivot_spool_piece = s3d.transform(pivot_spool("pivot_spool_piece"), x=8.42, y=-6.57, z=50.01, rz=-25.98)
    return s3d.group("pivot_support", pivot_spool_piece)


def drive_arm_body(name):
    drive_arm_piece = s3d.transform(drive_crank(f"{name}_piece"), x=0, y=-40, z=-12.5, rz=-90)
    return s3d.group(name, drive_arm_piece)


def idler_arm_body(name):
    idler_arm_piece = s3d.transform(idler_crank(f"{name}_piece"), x=40, y=0, z=-12.5)
    return s3d.group(name, idler_arm_piece)


def drive_crank(name, w=240, d=160, t=25, bore_d=100):
    radius = d / 2
    bore_x = -40
    right_x = w / 2
    span = right_x - bore_x
    disk = s3d.at(s3d.extrude("end", s3d.circle(d), t, both=True), x=bore_x)
    body = s3d.at(s3d.extrude("extension", s3d.rect(span, d), t, both=True), x=(bore_x + right_x) / 2)
    plate = s3d.join(disk, body)
    s3d.hole(plate, bore_d, on=s3d.grid(1, 1).move(x=bore_x))
    return plate


def pivot_spool(name, diameter=140, height=100, shaft_d=100):
    flange_h = height / 4
    inner_d = diameter * 0.87
    waist_h = height / 2
    waist = s3d.extrude(name, s3d.circle(shaft_d), waist_h, both=True)
    lower = s3d.at(s3d.cone("lower flange", inner_d, flange_h, d2=diameter), z=-height / 2)
    upper = s3d.at(s3d.cone("upper flange", diameter, flange_h, d2=inner_d), z=height / 2 - flange_h)
    return s3d.join(waist, lower, upper)


def idler_crank(name, w=240, d=160, t=25, bore_d=100):
    radius = d / 2
    center_x = -w / 2 + radius
    round_end = s3d.extrude(name, s3d.circle(d), t, both=True)
    round_end = s3d.at(round_end, x=center_x)
    extension_w = w - radius
    extension = s3d.extrude("extension", s3d.rect(extension_w, d), t, both=True)
    extension = s3d.at(extension, x=center_x + extension_w / 2)
    plate = s3d.join(round_end, extension)
    s3d.hole(plate, bore_d, on=(center_x, 0))
    return plate
