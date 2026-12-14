import sand3d as s3d


def twin_wheel():
    part_b = part_b_body()
    upper_wheel = spinning_wheel(part_b, "upper_wheel", x=-0.02, y=-0.03, z=253.98, rx=180)
    lower_wheel = spinning_wheel(part_b, "lower_wheel", x=-0.02, y=-0.03, z=135.49, piece_rz=-43.74)
    return s3d.assembly("twin_wheel", part_b, upper_wheel, lower_wheel)


def spinning_wheel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, piece_rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    wheel = s3d.at(wheel_body(f"{name}", rz=piece_rz), on=frame)
    s3d.joint(f"{name}_spin", wheel, frame, kind="continuous")
    return wheel


def part_b_body():
    axle_piece = s3d.transform(axle("part_b_axle"), x=-0.02, y=-0.03, z=126.98, rx=0, ry=0, rz=0)
    return s3d.group("part_b_body", axle_piece)


def wheel_body(name, rz=0):
    wheel_piece = s3d.transform(wheel(f"{name}_piece"), x=0, y=0, z=42.29, rx=0, ry=0, rz=rz)
    return s3d.group(name, wheel_piece)


def wheel(name):
    ob = s3d.extrude(name, s3d.circle(160.97), 17.02, both=True)
    s3d.hole(ob, 36.53)
    return s3d.at(ob)


def axle(name):
    return s3d.at(s3d.extrude(name, s3d.circle(36.28), 254.0, both=True))
