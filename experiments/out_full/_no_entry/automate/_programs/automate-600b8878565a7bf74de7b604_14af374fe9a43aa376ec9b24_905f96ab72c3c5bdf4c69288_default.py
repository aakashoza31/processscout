import math
import sand3d as s3d


def articulated_gripper():
    base = base_body()
    turntable = spinning_turntable(base, "turntable", x=0.03, y=-0.02, z=6.9, rx=-179.37, ry=1.11, rz=38.67)
    rear_linkage = linkage(turntable, "rear_linkage", y=-0.07, z=-45, rx=-90, ry=77.92, rz=90)
    upper_linkage = coupler_linkage(rear_linkage, "upper_linkage", x=75, z=-35)
    front_linkage = spinning_linkage_(upper_linkage, "front_linkage", x=75, z=35, rz=177.67)
    wrist = spinning_wrist(front_linkage, "wrist", y=40, rx=180, rz=-168.22)
    gripper = spinning_gripper(wrist, "gripper", x=-11.18, z=0.01, rx=-90, ry=54.12, rz=-90)
    return s3d.assembly(
        "articulated_gripper", base, turntable, rear_linkage, upper_linkage, front_linkage, wrist, gripper
    )


def spinning_turntable(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    turntable = s3d.at(turntable_body(name), on=frame)
    s3d.joint(f"{name}_spin", turntable, frame, kind="continuous")
    return turntable


def linkage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    linkage = s3d.at(rear_linkage_body(name), on=frame)
    s3d.joint(f"{name}_spin", linkage, frame, kind="continuous")
    return linkage


def coupler_linkage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    linkage = s3d.at(upper_linkage_body(name), on=frame)
    s3d.joint(f"{name}_spin", linkage, frame, kind="continuous")
    return linkage


def spinning_linkage_(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    linkage = s3d.at(front_linkage_body(name), on=frame)
    s3d.joint(f"{name}_spin", linkage, frame, kind="continuous")
    return linkage


def spinning_wrist(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    wrist = s3d.at(wrist_body(name), on=frame)
    s3d.joint(f"{name}_spin", wrist, frame, kind="continuous")
    return wrist


def spinning_gripper(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    gripper = s3d.at(gripper_body(name), on=frame)
    s3d.joint(f"{name}_spin", gripper, frame, kind="continuous")
    return gripper


def base_body():
    base_plate_piece = base_plate("base_plate_piece")
    base_plate_piece = s3d.transform(base_plate_piece, x=-0.02, y=-0.03, z=4.4, rx=0.21, ry=1.26, rz=18.59)
    return s3d.group("base", base_plate_piece)


def turntable_body(name):
    piece = rotary_pedestal(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=-0.07, z=-30, rx=180, ry=0, rz=0)
    return s3d.group(name, piece)


def rear_linkage_body(name):
    cross_shaft = rod(f"{name}_cross_shaft", d=10, length=70)
    cross_shaft = s3d.transform(cross_shaft, x=0, y=0, z=0, rx=90, ry=0, rz=0)
    long_link_1 = long_link(f"{name}_long_link_1")
    long_link_1 = s3d.transform(long_link_1, x=37.5, y=0, z=30, rx=0, ry=90, rz=0)
    long_link_2 = long_link(f"{name}_long_link_2")
    long_link_2 = s3d.transform(long_link_2, x=37.5, y=0, z=-30, rx=0, ry=90, rz=0)
    return s3d.group(name, cross_shaft, long_link_1, long_link_2)


def upper_linkage_body(name):
    long_link_piece = long_link(f"{name}_long_link")
    long_link_piece = s3d.transform(long_link_piece, x=37.5, y=0, z=35, rx=0, ry=90, rz=0)
    cross_shaft = rod(f"{name}_cross_shaft", d=10, length=70)
    cross_shaft = s3d.transform(cross_shaft, x=0, y=0, z=35, rx=90, ry=0, rz=0)
    return s3d.group(name, long_link_piece, cross_shaft)


def front_linkage_body(name):
    pivot_pin_1 = rod(f"{name}_pivot_pin_1", d=10, length=40)
    pivot_pin_1 = s3d.transform(pivot_pin_1, x=0, y=0, z=0, rx=90, ry=0, rz=0)
    short_link_1 = short_link(f"{name}_short_link_1")
    short_link_1 = s3d.transform(short_link_1, x=0, y=20, z=-15, rx=0, ry=90, rz=90)
    short_link_2 = short_link(f"{name}_short_link_2")
    short_link_2 = s3d.transform(short_link_2, x=0, y=20, z=15, rx=0, ry=90, rz=90)
    pivot_pin_2 = rod(f"{name}_pivot_pin_2", d=10, length=40)
    pivot_pin_2 = s3d.transform(pivot_pin_2, x=0, y=40, z=0, rx=90, ry=0, rz=0)
    return s3d.group(name, pivot_pin_1, short_link_1, short_link_2, pivot_pin_2)


def wrist_body(name):
    piece = pivot_hub(f"{name}_piece")
    piece = s3d.transform(piece, x=2.06, y=0, z=0.01, rx=0, ry=90, rz=-90)
    return s3d.group(name, piece)


def gripper_body(name):
    piece = three_prong_gripper(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=0, z=-15, rx=0, ry=90, rz=-90)
    return s3d.group(name, piece)


def long_link(name, width=30, thickness=10, length=105, bore_d=10, spacing=75):
    plate = s3d.at(s3d.extrude(name, s3d.slot(length, width), thickness, both=True), ry=90)
    frames = s3d.grid(1, 2, 0, spacing, on=s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1)))
    s3d.hole(plate, bore_d, on=frames, depth=2 * thickness)
    return plate


def rod(name, d, length):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True), rx=90)


def short_link(name, w=10, d=30, h=70, bore_d=10, pitch=40):
    ob = s3d.at(s3d.extrude(name, s3d.slot(h, d), w, both=True), ry=90)
    base = s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1))
    frames = s3d.grid(1, 2, 0, pitch, on=base)
    s3d.hole(ob, bore_d, on=frames)
    return ob


def base_plate(name):
    return s3d.extrude(name, s3d.rect(150.0, 150.0), 5.0, both=True)


def pivot_hub(name, length=19.95, diameter=30, bore_d=10, center_y=-2.06, flat_y=-13.24):
    hub = s3d.at(s3d.extrude(name, s3d.circle(diameter), length, both=True), ry=90, y=center_y)
    cap = s3d.at(s3d.box("cap_tool", diameter * 2, diameter * 2, length * 2), y=flat_y - diameter, z=-length)
    s3d.cut(hub, cap)
    bore_frame = s3d.Frame((0, center_y, 0), normal=(1, 0, 0))
    s3d.hole(hub, bore_d, on=bore_frame)
    return hub


def rotary_pedestal(name, base_d=100, base_h=30, lug_d=60, lug_length=50, bore_d=10):
    base = s3d.at(s3d.cylinder("base", base_d, base_h), z=-base_h)
    lug_round = s3d.at(s3d.cylinder("lug", lug_d, lug_length), ry=90, x=-lug_length / 2)
    upper = s3d.box("upper", lug_length, lug_d, lug_d / 2)
    lug = s3d.intersect(lug_round, upper)
    s3d.hole(lug, bore_d, on=s3d.Frame((-lug_length / 2, 0, lug_d / 4), normal=(1, 0, 0)))
    s3d.join(base, lug)
    return base


def three_prong_gripper(name, body_d=20, length=15, prong_d=4, prong_length=15, radius=7):
    hub = s3d.extrude("hub", s3d.circle(body_d), length, both=True)
    hub = s3d.at(hub, ry=90, x=-length / 2)
    prong = s3d.extrude("prong", s3d.circle(prong_d), prong_length, both=True)
    frame = s3d.Frame(origin=(prong_length / 2, 0, 0), normal=(1, 0, 0))
    prongs = s3d.at(prong, on=s3d.ring(3, radius, start=90, on=frame))
    s3d.join(hub, prongs)
    return hub
