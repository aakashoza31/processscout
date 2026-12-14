import sand3d as s3d


def rotary_actuator():
    stationary_mount = stationary_mount_body()
    pivot_shaft = pivot(stationary_mount, "pivot_shaft", x=-6.94, y=-5.77, z=6.65, rx=90, ry=-5)
    output_carriage = carriage(pivot_shaft, "output_carriage", z=-10.5)
    return s3d.assembly("rotary_actuator", stationary_mount, pivot_shaft, output_carriage)


def pivot(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pivot_shaft = s3d.at(pivot_shaft_body(name), on=frame)
    s3d.joint(f"{name}_slide", pivot_shaft, frame, kind="prismatic", range=(-1.2, 1.2))
    s3d.joint(f"{name}_spin", pivot_shaft, frame, kind="continuous")
    return pivot_shaft


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    output_carriage = s3d.at(output_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", output_carriage, frame, kind="prismatic", range=(-2, 2))
    return output_carriage


def stationary_mount_body():
    rear_cover_piece = s3d.transform(rear_cover("rear_cover"), x=-9.47, y=-0.77, z=35.54, ry=-5)
    return s3d.group("stationary_mount", rear_cover_piece)


def pivot_shaft_body(name):
    pivot_shaft_piece = s3d.transform(pivot_pin(f"{name}_piece"), x=0, y=0, z=-6, rx=90)
    return s3d.group(name, pivot_shaft_piece)


def output_carriage_body(name):
    output_carriage_piece = s3d.transform(output_housing(f"{name}_piece"), x=9.5, y=28.85, z=4.7, rx=-90)
    return s3d.group(name, output_carriage_piece)


def rear_cover(name):
    plate = s3d.extrude(name, s3d.circle(56), 10, both=True)
    upper = s3d.extrude("upper_ear", s3d.rect(21, 11, r=4), 10, both=True)
    lower = s3d.extrude("lower_ear", s3d.rect(12, 11, r=4), 10, both=True)
    s3d.transform(upper, y=28)
    s3d.transform(lower, y=-28)
    s3d.join(plate, upper, lower)
    s3d.hole(plate, 3.9, on=(0, -29))
    s3d.hole(plate, 3.9, on=(5.05, 28.35))
    s3d.hole(plate, 6, on=(-12.22, 28.49))
    s3d.hole(plate, 6, on=(12.21, 28.49))
    s3d.hole(plate, 10, on=s3d.grid(2, 1, 17.4).move(y=-31.83))
    s3d.hole(plate, 8.4, on=(0, -28.85))
    return s3d.transform(plate, rx=90)


def output_housing(
    name,
    width=75,
    depth=20,
    height=66.1,
    disk_d=56,
    plate_t=5.3,
    center_x=-9.5,
    cheek_d=30,
    cheek_x=7.74,
    cheek_z=5.19,
    shaft_d=15,
    shaft_l=14.86,
    lug_w=18,
    lug_h=10,
    lug_r=3,
    lower_d=8.4,
    lower_z=-28.85,
    hole_d=3.9,
    slot_pitch=10.1,
    slot_z=28.35,
):
    face_y = (depth - plate_t) / 2
    plate = s3d.at(s3d.extrude(name, s3d.circle(disk_d), plate_t, both=True), x=center_x, y=face_y, rx=90)
    cheek = s3d.at(s3d.extrude("cheek", s3d.circle(cheek_d), depth, both=True), x=cheek_x, z=cheek_z, rx=90)
    other = s3d.transform(s3d.copy(cheek), mirror="z")
    s3d.join(cheek, other)
    s3d.hole(cheek, disk_d, on=s3d.Frame((center_x, depth / 2, 0), (0, 1, 0)))
    s3d.join(plate, cheek)
    top = s3d.at(
        s3d.extrude("upper_lug", s3d.rect(lug_w, lug_h, r=lug_r), plate_t, both=True),
        x=center_x,
        y=face_y,
        z=height / 2 - lug_h / 2,
        rx=90,
    )
    lower = s3d.at(
        s3d.extrude("lower_lug", s3d.circle(lower_d), plate_t, both=True), x=center_x, y=face_y, z=lower_z, rx=90
    )
    shaft = s3d.at(
        s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True), x=width / 2 - shaft_l / 2, y=-plate_t / 2, ry=90
    )
    s3d.join(plate, top, lower, shaft)
    mounting_holes(plate, center_x, depth / 2, hole_d, slot_pitch, slot_z, lower_z)
    return plate


def mounting_holes(ob, cx, y, d, pitch, z, lower_z):
    frame = s3d.Frame((cx, y, z), (0, 1, 0))
    s3d.pocket(ob, s3d.slot(pitch + d, d), on=frame)
    s3d.hole(ob, d, on=s3d.Frame((cx, y, lower_z), (0, 1, 0)))
    return ob


def pivot_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(3.9), 12.0, both=True), rx=90)
