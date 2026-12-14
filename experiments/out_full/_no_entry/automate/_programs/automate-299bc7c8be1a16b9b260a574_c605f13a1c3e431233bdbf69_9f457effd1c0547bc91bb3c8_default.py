import math
import sand3d as s3d


def crank_mechanism():
    enclosure = enclosure_body()
    crankshaft_carriage = crankshaft(enclosure, "crankshaft_carriage", x=-21.61, z=25.4, rx=-90, ry=-4.16, rz=-90)
    left_pivot_arm = crank_arm(crankshaft_carriage, "left_pivot_arm", y=-13.59, z=19.05, rz=3.6)
    right_pivot_arm = crank_arm(crankshaft_carriage, "right_pivot_arm", y=12.7, z=57.39, rz=3.27)
    return s3d.assembly("crank_mechanism", enclosure, crankshaft_carriage, left_pivot_arm, right_pivot_arm)


def enclosure_body():
    front_panel_piece = s3d.transform(block("front_panel_piece", 58.42, 3.81, 63.5), x=51.42, z=31.75, rz=90)
    rear_panel_piece = s3d.transform(rear_panel("rear_panel_piece"), x=-19.71, z=31.75, rz=90)
    side_panel_1 = s3d.transform(block("side_panel_1", 71.12, 3.81, 63.5), x=13.95, y=-27.31, z=31.75)
    side_panel_2 = s3d.transform(block("side_panel_2", 71.12, 3.81, 63.5), x=13.95, y=27.3, z=31.75)
    return s3d.group("enclosure", front_panel_piece, rear_panel_piece, side_panel_1, side_panel_2)


def crankshaft(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    role = s3d.at(crankshaft_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", role, frame, kind="continuous")
    return role


def crank_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    role = s3d.at(pivot_arm_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", role, frame, kind="continuous")
    return role


def crankshaft_carriage_body(name):
    piece = s3d.transform(bent_crankshaft(f"{name}_piece"), y=-0.45, z=19.05, ry=90, rz=90)
    return s3d.group(name, piece)


def pivot_arm_body(name):
    curved_crank_link_piece = s3d.transform(
        curved_crank_link(f"{name}_curved_crank_link"), y=-40.97, z=-1.34, ry=-90, rz=90
    )
    pivot_arm_piece = s3d.transform(pivot_arm(f"{name}_pivot_arm"), y=-15.24, rx=90)
    return s3d.group(name, curved_crank_link_piece, pivot_arm_piece)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def curved_crank_link(name, length=21.34, thickness=3.81, height=13.35, bore_d=1.79):
    profile = crank_outline(length, height)
    plate = s3d.extrude(name, profile, thickness, both=True)
    plate = s3d.at(plate, rx=90)
    s3d.hole(plate, bore_d, on=s3d.Frame((-5.27, 0, 3.68), normal=(0, 1, 0)))
    return plate


def crank_outline(length, height):
    upper = [
        (-0.486, 0.193),
        (-0.351, 0.273),
        (-0.305, 0.36),
        (-0.276, 0.449),
        (-0.211, 0.494),
        (-0.122, 0.483),
        (-0.042, 0.434),
        (-0.014, 0.352),
        (-0.016, 0.157),
        (0.009, 0.03),
        (0.066, -0.075),
        (0.141, -0.127),
        (0.202, -0.127),
        (0.258, -0.105),
        (0.417, 0.022),
        (0.469, 0.049),
        (0.486, 0.03),
        (0.469, -0.105),
        (0.422, -0.247),
        (0.38, -0.352),
        (0.323, -0.419),
        (0.213, -0.494),
    ]
    lower = [
        (-0.087, -0.494),
        (-0.164, -0.382),
        (-0.211, -0.277),
        (-0.239, -0.082),
        (-0.267, 0.037),
        (-0.309, 0.09),
        (-0.412, 0.157),
        (-0.486, 0.193),
    ]
    upper_curve = s3d.spline([(x * length, z * height) for x, z in upper])
    lower_curve = s3d.spline([(x * length, z * height) for x, z in lower])
    return s3d.poly([upper_curve, (-0.087 * length, -0.494 * height), lower_curve])


def rear_panel(name, w=50.8, t=3.81, h=63.5, hole_d=6.35, hole_z=-6.35):
    panel = s3d.extrude(name, s3d.rect(w, t), h, both=True)
    s3d.hole(panel, hole_d, on=s3d.local(panel, z=hole_z, rx=90))
    return panel


def bent_crankshaft(name, length=101.6, diameter=6.35, height=32.64):
    quarter = length / 4
    level = height * 0.58
    step = level / 3
    path = [
        (-length / 2, 0, level),
        (-quarter, 0, level),
        (-quarter, 0, step),
        (-quarter / 2, 0, step),
        (-quarter / 2, 0, -step),
        (quarter / 2, 0, -step),
        (quarter / 2, 0, step),
        (quarter, 0, step),
        (quarter, 0, level),
        (length / 2, 0, level),
    ]
    shaft = s3d.wire(name, path, diameter)
    return s3d.at(shaft, z=-height / 6)


def pivot_arm(name, w=12.7, d=3.81, h=38.1, bore_d=6.35):
    arm = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    s3d.hole(arm, bore_d, on=s3d.Frame((0, 0, -h * 0.4), normal=(0, -1, 0)))
    return arm
