import sand3d as s3d


def table():
    corner_leg = corner_leg_body()
    part_b_body = sliding_body(corner_leg, "part_b_body", x=686.89, y=433, z=457.21)
    left_leg = leg(part_b_body, "left_leg", x=-1.65, y=-864.77)
    far_leg = leg(part_b_body, "far_leg", x=-1367.22, y=-857.6)
    right_leg = leg(part_b_body, "right_leg", x=-1368.67, y=0.56)
    return s3d.assembly("table", corner_leg, part_b_body, left_leg, far_leg, right_leg)


def sliding_body(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(part_b_body(name), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=(-381, 0))
    return body


def leg(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(leg_body(name), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=(-45.7, 45.7))
    return body


def corner_leg_body():
    piece = s3d.transform(table_leg("table_leg_1"), x=686.89, y=433, z=228.61)
    return s3d.group("corner_leg", piece)


def part_b_body(name, w=1524, d=1016, t=76.2):
    piece = s3d.transform(tabletop(f"{name}_piece", w=w, d=d, t=t), x=-686.84, y=-433.04, z=-38.1)
    return s3d.group(name, piece)


def leg_body(name):
    piece = s3d.transform(table_leg(f"{name}_piece"), z=-228.6)
    return s3d.group(name, piece)


def table_leg(name):
    return s3d.at(s3d.extrude(name, s3d.circle(127.0), 457.2, both=True))


def tabletop(name, w=1524, d=1016, t=76.2, hole_d=127):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(plate, hole_d, on=[(-680.37, -424.56), (685.2, -431.73), (-681.83, 433.59), (686.84, 433.04)])
    return plate
