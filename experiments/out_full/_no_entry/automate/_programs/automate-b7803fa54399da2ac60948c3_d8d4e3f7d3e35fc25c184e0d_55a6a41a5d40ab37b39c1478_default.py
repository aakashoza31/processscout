import math
import sand3d as s3d


def adjustable_linkage():
    central_link = central_link_body()
    left_arm = crank_arm(central_link, "left_arm", x=5.06, y=-6.32, z=121.96, rx=90)
    right_arm = rocker_arm(central_link, "right_arm", x=-5.1, y=-6.32, z=121.96, rx=90)
    return s3d.assembly("adjustable_linkage", central_link, left_arm, right_arm)


def crank_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    left_arm = s3d.at(left_arm_body(name), on=frame)
    s3d.joint(f"{name}_spin", left_arm, frame, kind="continuous")
    return left_arm


def rocker_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    right_arm = s3d.at(right_arm_body(name), on=frame)
    s3d.joint(f"{name}_spin", right_arm, frame, kind="continuous")
    return right_arm


def central_link_body():
    pivot_pin_1 = s3d.transform(pivot_pin("pivot_pin_1"), x=-5.1, y=0.03, z=121.96)
    slotted_link_piece = s3d.transform(slotted_link("slotted_link_piece"), x=-0.02, y=0.03, z=167.24)
    pivot_pin_2 = s3d.transform(pivot_pin("pivot_pin_2"), x=5.06, y=0.03, z=121.96)
    return s3d.group("central_link", pivot_pin_1, slotted_link_piece, pivot_pin_2)


def left_arm_body(name):
    perforated = s3d.transform(perforated_arm(f"{name}_perforated_arm"), x=0, y=-58.42, z=-6.35, rx=-90)
    spacer = s3d.transform(spacer_pin(f"{name}_spacer_pin"), x=-1.27, y=-10.16, z=-6.35, rx=90)
    return s3d.group(name, perforated, spacer)


def right_arm_body(name):
    spacer = s3d.transform(spacer_pin(f"{name}_spacer_pin"), x=1.27, y=-10.16, z=-6.35, rx=90)
    perforated = s3d.transform(perforated_arm(f"{name}_perforated_arm"), x=0, y=-58.42, z=-6.35, rx=90, rz=180)
    return s3d.group(name, spacer, perforated)


def perforated_arm(
    name,
    w=10.16,
    d=12.7,
    length=127,
    channel=3.81,
    bottom_r=3.81,
    hole_d=6.35,
    pitch=16.51,
    slot_length=12.7,
    small_d=5.08,
    small_z=48.26,
    round_z=35.56,
    low_z=-40.64,
):
    top = length / 2 - w / 2
    bottom = -length / 2
    profile = s3d.poly(
        [
            (-w / 2, bottom + bottom_r),
            s3d.arc(center=(-w / 2 + bottom_r, bottom + bottom_r), r=bottom_r, start=180, end=270),
            (w / 2 - bottom_r, bottom),
            s3d.arc(center=(w / 2 - bottom_r, bottom + bottom_r), r=bottom_r, start=270, end=360),
            (w / 2, top),
            s3d.arc(center=(0, top), r=w / 2, start=0, end=180),
        ]
    )
    arm = s3d.at(s3d.extrude(name, profile, d, both=True), rx=90)
    arm = channel_cut(arm, w, channel, length, d)
    return perforations(arm, hole_d, pitch, slot_length, round_z, low_z, small_d, small_z, top, bottom_r, w, d)


def channel_cut(arm, w, gap, length, d):
    floor = -length / 2 + d
    tool = s3d.at(s3d.box("channel", w, gap, length - d), z=floor)
    return s3d.cut(arm, tool)


def perforations(arm, diameter, pitch, slot_length, round_z, low_z, small_d, small_z, top, bottom_r, w, d):
    plane = s3d.Frame((0, d / 2, 0), normal=(0, 1, 0))
    frames = s3d.grid(1, 4, 0, pitch, on=plane).move(y=(round_z + low_z) / 2)
    s3d.pocket(arm, s3d.slot(slot_length, diameter), on=frames.turn(rz=90), depth=d)
    s3d.hole(arm, diameter, on=plane.move(y=round_z))
    s3d.hole(arm, diameter, on=plane.move(y=low_z))
    s3d.hole(arm, small_d, on=plane.move(x=-(w / 2 - bottom_r), y=small_z))
    s3d.hole(arm, 2 * bottom_r, on=plane.move(y=top))
    return arm


def rod(name, d, length):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True), rx=90)


def pivot_pin(name):
    return rod(name, d=7.11, length=12.7)


def spacer_pin(name):
    return rod(name, d=4.83, length=12.7)


def slotted_link(name, width=20.32, thickness=2.54, height=110.89, crown_z=41.08, neck_z=-32.58, eye_z=-45.28):
    u = thickness
    half = width / 2
    tip_angle = math.degrees(math.acos(1 / 3))
    outline = s3d.poly(
        [
            (half, neck_z),
            (half, crown_z),
            s3d.arc(center=(-2 * u, crown_z), r=6 * u, start=0, end=tip_angle),
            s3d.arc(center=(2 * u, crown_z), r=6 * u, start=180 - tip_angle, end=180),
            (-half, neck_z),
            (-2.5 * u, neck_z),
            s3d.arc(center=(-2.5 * u, neck_z - u), r=u, start=90, end=-90),
            s3d.arc(center=(-2 * u, eye_z + u), r=2 * u, start=90, end=180),
            (-half, eye_z - u),
            s3d.arc(center=(-2 * u, eye_z - u), r=2 * u, start=180, end=270),
            (-1.5 * u, eye_z - 3 * u),
            s3d.arc(center=(-1.5 * u, -height / 2), r=u, start=90, end=0),
            (0.5 * u, -height / 2),
            s3d.arc(center=(1.5 * u, -height / 2), r=u, start=180, end=90),
            (2 * u, eye_z - 3 * u),
            s3d.arc(center=(2 * u, eye_z - u), r=2 * u, start=270, end=360),
            (half, eye_z + u),
            s3d.arc(center=(2 * u, eye_z + u), r=2 * u, start=0, end=90),
            s3d.arc(center=(2.5 * u, neck_z - u), r=u, start=270, end=90),
            (half, neck_z),
        ]
    )
    plate = s3d.extrude(name, outline, u, both=True)
    plate = cut_slots(plate, u, crown_z, neck_z)
    plate = drill_eyes(plate, u, eye_z)
    return s3d.at(plate, rx=90)


def cut_slots(plate, u, top, bottom):
    r = 4 * u
    a = math.degrees(math.acos(3 / 4))
    b = math.degrees(math.acos(1 / 4))
    profile = s3d.poly(
        [
            (u, bottom + math.sqrt(r * r - u * u)),
            s3d.arc(center=(0, bottom), r=r, start=b, end=a),
            (3 * u, top - math.sqrt(r * r - (3 * u) ** 2)),
            s3d.arc(center=(0, top), r=r, start=-a, end=-b),
        ]
    )
    tool = s3d.extrude("slot", profile, 2 * u, both=True)
    twin = s3d.transform(s3d.copy(tool), mirror="x")
    return s3d.cut(plate, tool, twin)


def drill_eyes(plate, u, eye_z):
    frames = s3d.grid(2, 1, 4 * u, on=s3d.Frame((0, eye_z, 0)))
    return s3d.hole(plate, 3 * u, on=frames)
