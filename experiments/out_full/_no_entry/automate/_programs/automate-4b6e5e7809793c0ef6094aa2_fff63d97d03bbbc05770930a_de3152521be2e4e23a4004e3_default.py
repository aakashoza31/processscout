import sand3d as s3d


def telescoping_rod():
    outer_tube_support = outer_tube_support_body()
    sliding_rod = rod(outer_tube_support, "sliding_rod", z=164.73)
    return s3d.assembly("telescoping_rod", outer_tube_support, sliding_rod)


def rod(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_rod = s3d.at(sliding_rod_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_rod, frame, kind="prismatic", range=(-119.6, 0))
    s3d.joint(f"{name}_spin", sliding_rod, frame, kind="continuous")
    return sliding_rod


def outer_tube_support_body():
    tube_piece = s3d.transform(outer_tube("outer_tube_support_outer_tube"), x=0, y=0, z=103.53, rx=90, ry=0, rz=0)
    cap_piece = s3d.transform(end_cap("outer_tube_support_end_cap"), x=0, y=0, z=13.01, rx=90, ry=0, rz=0)
    return s3d.group("outer_tube_support", tube_piece, cap_piece)


def sliding_rod_body(name):
    rod_piece = s3d.transform(inner_rod(f"{name}_inner_rod"), x=0, y=0, z=0, rx=90, ry=0, rz=0)
    cap_piece = s3d.transform(end_cap(f"{name}_end_cap"), x=0, y=0, z=58.26, rx=-90, ry=0, rz=180)
    return s3d.group(name, rod_piece, cap_piece)


def outer_tube(name):
    ob = s3d.extrude(name, s3d.circle(12.7), 154.94, both=True)
    s3d.hole(ob, 6.35)
    return s3d.at(ob, rx=90)


def inner_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(6.35), 90.42, both=True), rx=90)


def end_cap(name, diameter=12.7, overall_length=26.1):
    radius = diameter / 2
    shaft_length = overall_length - radius
    tip_center = -overall_length / 2 + radius
    shaft = s3d.at(s3d.extrude(name, s3d.circle(diameter), shaft_length, both=True), y=radius / 2, rx=90)
    ball = s3d.at(s3d.sphere("round_tip", diameter), y=tip_center, z=-radius)
    return s3d.join(shaft, ball)
