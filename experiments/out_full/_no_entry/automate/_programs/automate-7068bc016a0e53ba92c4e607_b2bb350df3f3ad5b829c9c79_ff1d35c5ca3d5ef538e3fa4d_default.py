import math
import sand3d as s3d


def pivoting_rod_mechanism():
    center_hub = center_hub_body()
    part_a_body = pivot_shaft(center_hub, "part_a_body", x=-15.68, y=-0.03, z=420.03, rx=-90)
    left_arm = crank_arm(center_hub, "left_arm", x=-15.68, y=-329.57, z=420.03, rx=-90, ry=81.07)
    right_arm = crank_arm(center_hub, "right_arm", x=-15.68, y=329.51, z=420.03, rx=90, ry=88.16)
    return s3d.assembly("pivoting_rod_mechanism", center_hub, part_a_body, left_arm, right_arm)


def pivot_shaft(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(part_a_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def crank_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(arm_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def center_hub_body():
    piece = curved_hub("center_hub_piece")
    piece = s3d.transform(piece, x=-15.68, y=-0.03, z=420.03)
    return s3d.group("center_hub", piece)


def part_a_body(name):
    piece = support_shaft(f"{name}_piece")
    piece = s3d.transform(piece, y=-80, rx=90)
    return s3d.group(name, piece)


def arm_body(name):
    piece = bent_arm(f"{name}_piece")
    piece = s3d.transform(piece, x=101.32, y=0, z=156.02, rx=59.45, rz=-90)
    return s3d.group(name, piece)


def support_shaft(name):
    ob = s3d.extrude(name, s3d.circle(13.0), 1000.0, both=True)
    s3d.hole(ob, 6.5)
    return s3d.at(ob)


def curved_hub(name):
    return s3d.at(s3d.extrude(name, s3d.circle(6.5), 35.0, both=True), rx=90)


def bent_arm(name, width=13, reach=188.24, height=547.28):
    radius = width / 2
    upright_y = reach / 2 - radius
    tip_y = -reach / 2 + radius / 2
    tip_z = height / 2 - radius * math.sqrt(3) / 2
    bend_z = tip_z - (upright_y - tip_y) / math.sqrt(3)
    return s3d.wire(name, [(0, upright_y, -height / 2), (0, upright_y, bend_z), (0, tip_y, tip_z)], width)
