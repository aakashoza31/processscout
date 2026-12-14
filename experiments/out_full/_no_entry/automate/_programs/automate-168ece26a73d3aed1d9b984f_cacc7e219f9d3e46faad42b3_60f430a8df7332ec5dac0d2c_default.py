import sand3d as s3d


def folding_slat_assembly():
    center_slat = center_slat_body()
    left_slat = spinning_slat(center_slat, "left_slat", x=-390.05, y=-38.07, z=16.88, rx=-90)
    right_slat = spinning_slat(center_slat, "right_slat", x=-390.05, y=38.13, z=16.88, rx=-90)
    outer_slat = spinning_slat(left_slat, "outer_slat", z=-38.1)
    return s3d.assembly("folding_slat_assembly", center_slat, left_slat, right_slat, outer_slat)


def spinning_slat(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    role = s3d.at(slat_body(name), on=frame)
    s3d.joint(f"{name}_spin", role, frame, kind="continuous")
    return role


def center_slat_body():
    slat_1 = slat("slat_1")
    slat_1 = s3d.transform(slat_1, x=-0.05, y=19.08, z=16.88)
    return s3d.group("center_slat", slat_1)


def slat_body(name):
    slat_piece = slat(f"{name}_piece")
    slat_piece = s3d.transform(slat_piece, x=390, y=0, z=19.05, rx=90)
    return s3d.group(name, slat_piece)


def slat(name, length=812.8, width=38.1, height=31.75, corner=1.5875, bore_d=12.7):
    rail_width = width * 2 / 3
    rail_height = height - bore_d
    rail = s3d.extrude(name, s3d.rect(rail_height, rail_width, r=corner), length - bore_d, both=True)
    rail = s3d.at(rail, ry=90, x=bore_d / 2, y=-width / 6, z=bore_d / 2)
    rail = add_eye(rail, length, width, height, bore_d)
    return rail


def add_eye(rail, length, width, height, bore_d):
    eye_x = -length / 2 + height / 2
    eye = s3d.extrude("eye", s3d.rect(height, height, r=bore_d), width, both=True)
    eye = s3d.at(eye, rx=90, x=eye_x)
    rail = s3d.join(rail, eye)
    rail = s3d.hole(rail, bore_d, on=s3d.Frame((eye_x, -width / 2, 0), normal=(0, -1, 0)))
    return rail
