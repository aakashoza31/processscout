import sand3d as s3d
import math


def robotic_arm():
    foundation = foundation_body()
    turntable = spinning_turntable(foundation, "turntable", x=0.03, y=-0.02, z=6.9, rx=-179.37, ry=1.11, rz=38.67)
    shoulder_linkage = linkage(turntable, "shoulder_linkage", y=-0.07, z=-45, rx=-90, ry=77.92, rz=90)
    upper_arm = arm(shoulder_linkage, "upper_arm", x=75, z=-35)
    elbow_linkage = spinning_linkage(upper_arm, "elbow_linkage", x=75, z=35, rz=177.67)
    wrist_hub = wrist(elbow_linkage, "wrist_hub", y=40, rz=-168.22)
    gripper = spinning_gripper(wrist_hub, "gripper", x=-11.18, rx=90, ry=-54.12, rz=90)
    return s3d.assembly(
        "robotic_arm", foundation, turntable, shoulder_linkage, upper_arm, elbow_linkage, wrist_hub, gripper
    )


def spinning_turntable(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    turntable = s3d.at(turntable_body(name), on=frame)
    s3d.joint(f"{name}_spin", turntable, frame, kind="continuous")
    return turntable


def linkage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    linkage_body = s3d.at(shoulder_linkage_body(name), on=frame)
    s3d.joint(f"{name}_spin", linkage_body, frame, kind="continuous")
    return linkage_body


def arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    arm_body = s3d.at(upper_arm_body(name), on=frame)
    s3d.joint(f"{name}_spin", arm_body, frame, kind="continuous")
    return arm_body


def spinning_linkage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    linkage_body = s3d.at(elbow_linkage_body(name), on=frame)
    s3d.joint(f"{name}_spin", linkage_body, frame, kind="continuous")
    return linkage_body


def wrist(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    wrist_body = s3d.at(wrist_hub_body(name), on=frame)
    s3d.joint(f"{name}_spin", wrist_body, frame, kind="continuous")
    return wrist_body


def spinning_gripper(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    gripper_body = s3d.at(gripper_body_func(name), on=frame)
    s3d.joint(f"{name}_spin", gripper_body, frame, kind="continuous")
    return gripper_body


def foundation_body():
    base_plate_piece = base_plate("foundation_base_plate")
    base_plate_piece = s3d.transform(base_plate_piece, x=-0.02, y=-0.03, z=4.4, rx=0.21, ry=1.26, rz=18.59)
    return s3d.group("foundation", base_plate_piece)


def turntable_body(name):
    piece = s3d.transform(rotating_pedestal(f"{name}_piece"), x=0, y=-0.07, z=-30, rx=180)
    return s3d.group(name, piece)


def shoulder_linkage_body(name):
    axle = s3d.transform(rod(f"{name}_long_axle", 10, 70), rx=90)
    link_1 = s3d.transform(long_link(f"{name}_long_link_1"), x=37.5, z=30, ry=90)
    link_2 = s3d.transform(long_link(f"{name}_long_link_2"), x=37.5, z=-30, ry=90)
    return s3d.group(name, axle, link_1, link_2)


def upper_arm_body(name):
    link = s3d.transform(long_link(f"{name}_long_link"), x=37.5, z=35, ry=90)
    axle = s3d.transform(rod(f"{name}_long_axle", 10, 70), z=35, rx=90)
    return s3d.group(name, link, axle)


def elbow_linkage_body(name):
    pin_1 = s3d.transform(rod(f"{name}_pivot_pin_1", 10, 40), rx=90)
    link_1 = s3d.transform(short_link(f"{name}_short_link_1"), x=0, y=20, z=-15, ry=90, rz=90)
    link_2 = s3d.transform(short_link(f"{name}_short_link_2"), x=0, y=20, z=15, ry=90, rz=90)
    pin_2 = s3d.transform(rod(f"{name}_pivot_pin_2", 10, 40), y=40, rx=90)
    return s3d.group(name, pin_1, link_1, link_2, pin_2)


def wrist_hub_body(name):
    piece = s3d.transform(elbow_hub(f"{name}_piece"), x=1.91, ry=90, rz=-90)
    return s3d.group(name, piece)


def gripper_body_func(name):
    piece = s3d.transform(three_finger_gripper(f"{name}_piece"), z=-15, ry=90, rz=-90)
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


def elbow_hub(name, length=20, outer_d=30, bore_d=10, width=26.18):
    radius = outer_d / 2
    axis_y = width / 2 - radius
    hub = s3d.at(s3d.extrude(name, s3d.circle(outer_d), length, both=True), ry=90, y=axis_y)
    hub = trim_flat(hub, length, outer_d, -width / 2)
    hub = drill_bore(hub, bore_d, length, axis_y)
    return hub


def trim_flat(hub, length, diameter, flat_y):
    tool = s3d.extrude("flat_tool", s3d.rect(length * 2, diameter), diameter * 2, both=True)
    tool = s3d.at(tool, y=flat_y - diameter / 2)
    return s3d.cut(hub, tool)


def drill_bore(hub, diameter, length, axis_y):
    return s3d.hole(hub, diameter, on=s3d.Frame((length / 2, axis_y, 0), normal=(1, 0, 0)))


def rotating_pedestal(name, base_d=100, base_h=30, lug_d=60, lug_length=50, bore_d=10):
    base = s3d.at(s3d.cylinder("base", base_d, base_h), z=-base_h)
    lug_round = s3d.at(s3d.cylinder("lug", lug_d, lug_length), ry=90, x=-lug_length / 2)
    upper = s3d.box("upper", lug_length, lug_d, lug_d / 2)
    lug = s3d.intersect(lug_round, upper)
    s3d.hole(lug, bore_d, on=s3d.Frame((-lug_length / 2, 0, lug_d / 4), normal=(1, 0, 0)))
    s3d.join(base, lug)
    return base


def three_finger_gripper(name, body_d=20, length=15, prong_d=4, prong_length=15, radius=7):
    hub = s3d.extrude("hub", s3d.circle(body_d), length, both=True)
    hub = s3d.at(hub, ry=90, x=-length / 2)
    prong = s3d.extrude("prong", s3d.circle(prong_d), prong_length, both=True)
    frame = s3d.Frame(origin=(prong_length / 2, 0, 0), normal=(1, 0, 0))
    prongs = s3d.at(prong, on=s3d.ring(3, radius, start=90, on=frame))
    s3d.join(hub, prongs)
    return hub
