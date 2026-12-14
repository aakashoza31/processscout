import sand3d as s3d


def motorized_cutting_head():
    cutting_head_carriage = cutting_head_carriage_body()
    drive_wheel_carriage = wheel(cutting_head_carriage, "drive_wheel_carriage", x=-209.97, y=114.51, z=39.53, ry=90)
    part_b_body = drive_shaft(drive_wheel_carriage, "part_b_body", z=-25)
    rear_drive_wheel = wheel(part_b_body, "rear_drive_wheel", z=450)
    front_drive_wheel = wheel(rear_drive_wheel, "front_drive_wheel", z=-25)
    return s3d.assembly(
        "motorized_cutting_head",
        cutting_head_carriage,
        drive_wheel_carriage,
        part_b_body,
        rear_drive_wheel,
        front_drive_wheel,
    )


def wheel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    role = s3d.at(drive_wheel_body(name), on=frame)
    s3d.joint(f"{name}_spin", role, frame, kind="continuous")
    return role


def drive_shaft(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    role = s3d.at(part_b_body(name), on=frame)
    s3d.joint(f"{name}_spin", role, frame, kind="continuous")
    return role


def cutting_head_carriage_body():
    drive_wheel_2 = s3d.transform(drive_wheel("cutting_head_carriage_drive_wheel_2"), x=-197.47, y=114.51, z=39.53)
    cutting_head_piece = s3d.transform(cutting_head("cutting_head_carriage_cutting_head"), x=25.03, y=-3.96, z=128.11)
    return s3d.group("cutting_head_carriage", drive_wheel_2, cutting_head_piece)


def drive_wheel_body(name):
    piece = s3d.transform(drive_wheel(f"{name}_piece"), x=0, y=0, z=-12.5, ry=90)
    return s3d.group(name, piece)


def part_b_body(name):
    piece = s3d.transform(part_b(f"{name}_piece"), x=0, y=0, z=225, ry=90)
    return s3d.group(name, piece)


def drive_wheel(name):
    ob = s3d.extrude(name, s3d.circle(79.0), 25.0, both=True)
    s3d.hole(ob, 20.0)
    return s3d.at(ob, ry=90)


def part_b(name):
    return s3d.at(s3d.extrude(name, s3d.circle(20.0), 450.0, both=True), ry=90)


def cutting_head(
    name,
    width=420,
    depth=300,
    height=200,
    extension=70,
    front_top=114,
    recess_back=66.85,
    recess_inner=150,
    recess_outer=306,
    bore_d=20,
    bore_y=118.47,
    bore_z=-88.58,
    shaft_d=50,
    shaft_y=59.6,
    shaft_z=66.25,
    pilot_d=10,
):
    length = width - extension
    center_x = -extension / 2
    outline = s3d.poly(
        [
            (-depth / 2, -height / 2),
            (depth / 2, -height / 2),
            (front_top, height / 2),
            (-depth / 2, height / 2),
        ]
    )
    body = s3d.at(s3d.extrude(name, outline, length), rx=90, rz=90, x=-width / 2)
    body = open_recess(body, center_x, recess_back, front_top, recess_inner, recess_outer, depth, height)
    body = axial_bore(body, bore_d, -width / 2, bore_y, bore_z, length)
    shaft = s3d.at(
        s3d.extrude("shaft", s3d.circle(shaft_d), extension), ry=90, x=width / 2 - extension, y=shaft_y, z=shaft_z
    )
    shaft = axial_bore(shaft, pilot_d, width / 2, shaft_y, shaft_z, extension, reverse=True)
    return s3d.join(body, shaft)


def open_recess(body, center_x, back, front, inner, outer, depth, height):
    slope = (outer - inner) / (2 * (front - back))
    far = depth
    far_half = inner / 2 + slope * (far - back)
    profile = s3d.poly(
        [
            (center_x - inner / 2, back),
            (center_x + inner / 2, back),
            (center_x + far_half, far),
            (center_x - far_half, far),
        ]
    )
    return s3d.cut(body, s3d.extrude("recess", profile, height / 2))


def axial_bore(body, diameter, x, y, z, length, reverse=False):
    direction = 90 if reverse else -90
    return s3d.hole(body, diameter, depth=length, on=s3d.Frame((x, y, z)).turn(ry=direction))
