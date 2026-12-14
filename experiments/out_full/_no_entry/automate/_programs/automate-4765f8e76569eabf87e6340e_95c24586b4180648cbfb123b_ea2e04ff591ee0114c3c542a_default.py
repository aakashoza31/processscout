import math
import sand3d as s3d


def spool_rack():
    part_d = part_d_body()
    lower_left_spool = spinning_spool(part_d, "lower_left_spool", x=53.98, y=-0.97, z=34.94, rx=-90)
    lower_right_spool = spinning_spool_(part_d, "lower_right_spool", x=-53.97, y=-0.97, z=34.94, rx=-90, ry=35.12)
    upper_left_spool = spinning_spool__(part_d, "upper_left_spool", x=53.98, y=-23.83, z=142.89, rx=-90)
    upper_right_spool = spinning_spool__(
        part_d, "upper_right_spool", x=-53.97, y=-23.83, z=142.89, rx=90, ry=-7.76, rz=-180
    )
    return s3d.assembly("spool_rack", part_d, lower_left_spool, lower_right_spool, upper_left_spool, upper_right_spool)


def spinning_spool(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    role = s3d.at(lower_left_spool_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", role, frame, kind="continuous")
    return role


def spinning_spool_(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    role = s3d.at(lower_right_spool_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", role, frame, kind="continuous")
    return role


def spinning_spool__(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    role = s3d.at(spool_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", role, frame, kind="continuous")
    return role


def part_d_body():
    axle_rod_1 = s3d.transform(axle_rod("axle_rod_1"), x=53.98, y=5.38, z=34.94, rx=0, ry=0, rz=0)
    axle_rod_2 = s3d.transform(axle_rod("axle_rod_2"), x=-53.97, y=0.3, z=142.89, rx=0, ry=0, rz=0)
    axle_rod_3 = s3d.transform(axle_rod("axle_rod_3"), x=-53.97, y=5.38, z=34.94, rx=0, ry=0, rz=0)
    axle_rod_4 = s3d.transform(axle_rod("axle_rod_4"), x=53.98, y=0.3, z=142.89, rx=0, ry=0, rz=0)
    end_knob_2 = s3d.transform(end_knob("end_knob_2"), x=-53.97, y=-65.61, z=142.89, rx=180, ry=0, rz=0)
    end_knob_4 = s3d.transform(end_knob("end_knob_4"), x=53.98, y=-65.61, z=142.89, rx=180, ry=0, rz=0)
    mounting_plate_piece = s3d.transform(mounting_plate("mounting_plate"), x=0.01, y=2.21, z=88.92, rx=0, ry=0, rz=0)
    return s3d.group(
        "part_d_body", axle_rod_1, axle_rod_2, axle_rod_3, axle_rod_4, end_knob_2, end_knob_4, mounting_plate_piece
    )


def lower_left_spool_body(name):
    end_knob_piece = s3d.transform(end_knob(f"{name}_end_knob"), x=-0.1, y=-0.03, z=-22.23, rx=-90, ry=0, rz=0)
    spool_piece = s3d.transform(spool(f"{name}_spool"), x=-0.1, y=-0.03, z=-11.43, rx=90, ry=0, rz=0)
    return s3d.group(name, end_knob_piece, spool_piece)


def lower_right_spool_body(name):
    spool_piece = s3d.transform(spool(f"{name}_spool"), x=0, y=0, z=-11.43, rx=90, ry=0, rz=0)
    end_knob_piece = s3d.transform(end_knob(f"{name}_end_knob"), x=0, y=0, z=-22.22, rx=-90, ry=0, rz=0)
    return s3d.group(name, spool_piece, end_knob_piece)


def spool_body(name):
    piece = s3d.transform(spool(f"{name}_piece"), x=0, y=0, z=11.43, rx=90, ry=0, rz=0)
    return s3d.group(name, piece)


def end_knob(name, d=25.4, length=12.7, bore_d=6.6, bore_depth=6.98):
    body = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(body, bore_d, depth=bore_depth, on=s3d.local(body, 0, 0, -length / 2))
    return s3d.at(body, rx=90)


def axle_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(6.35), 133.1, both=True), rx=90)


def spool(
    name,
    flange_d=25.4,
    length=22.86,
    bore_d=6.35,
    groove_r=8.89,
    groove_d=32.57,
    small_d=2.62,
    hole_x=-8.72,
    hole_z=2.22,
):
    radius = flange_d / 2
    half = length / 2
    major = groove_d / 2
    angle = math.degrees(math.acos((radius - major) / groove_r))
    shoulder = math.sqrt(groove_r**2 - (major - radius) ** 2)
    outline = s3d.poly(
        [
            (0, -half),
            (radius, -half),
            (radius, -shoulder),
            s3d.arc(center=(major, 0), r=groove_r, start=360 - angle, end=angle),
            (radius, half),
            (0, half),
        ]
    )
    body = s3d.revolve(name, outline)
    drill_bores(body, bore_d, small_d, hole_x, hole_z)
    return s3d.at(body, rx=90)


def drill_bores(body, bore_d, small_d, hole_x, hole_z):
    s3d.hole(body, bore_d, on=body.face("top"))
    s3d.hole(body, small_d, on=body.face("top").move(x=hole_x, y=hole_z))
    return body


def mounting_plate(name, w=177.8, t=6.35, hole_d=6.35, pitch=107.95):
    plate = s3d.extrude(name, s3d.rect(w, w), t, both=True)
    s3d.hole(plate, hole_d, on=s3d.grid(2, 2, pitch, pitch))
    s3d.at(plate, rx=90)
    return plate
