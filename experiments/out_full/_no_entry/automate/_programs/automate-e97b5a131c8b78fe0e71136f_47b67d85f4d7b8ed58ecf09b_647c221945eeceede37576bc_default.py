import math
import sand3d as s3d


def rocking_horse():
    pivot_support = pivot_support_body()
    left_rocker = rocker(pivot_support, "left_rocker", x=34.65, y=22.52, z=74.07, rx=90)
    part_b_body = sliding_spinning_body(pivot_support, "part_b_body", x=34.65, y=-19.48, z=74.07, rx=90)
    front_pivot = pivot(pivot_support, "front_pivot", x=34.65, y=19.52, z=74.07, ry=-90, rz=90)
    right_rocker = rocker(part_b_body, "right_rocker", z=-7, range=(-25, 0))
    rear_pivot = pivot(right_rocker, "rear_pivot", z=7, rx=-180, range=(0, 7))
    return s3d.assembly("rocking_horse", pivot_support, left_rocker, part_b_body, front_pivot, right_rocker, rear_pivot)


def rocker(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, range=(0, 32)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(rocker_body(name), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=range)
    return body


def sliding_spinning_body(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(part_b_body(name), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=(-7, 7))
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def pivot(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, range=(0, 39)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(pivot_body(name), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=range)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def pivot_support_body():
    piece = s3d.transform(pivot_shaft("pivot_support_pivot_shaft"), x=34.65, y=0.02, z=74.07)
    return s3d.group("pivot_support", piece)


def rocker_body(name):
    piece = s3d.transform(rocker_arm(f"{name}_piece"), x=47.09, y=18.61, z=5, rx=-90)
    return s3d.group(name, piece)


def part_b_body(name):
    piece = s3d.transform(part_b(f"{name}_piece"), x=-48.99, y=-8.11, z=-19.5, rx=-90)
    return s3d.group(name, piece)


def pivot_body(name):
    piece = s3d.transform(pivot_cap(f"{name}_piece"), x=-0.02, y=0.1, z=-2, rx=-90)
    return s3d.group(name, piece)


def pivot_shaft(name, body_d=10, body_l=25, shaft_d=3.3, shaft_l=7):
    body = s3d.at(s3d.cylinder(name, body_d, body_l), rx=90, y=body_l / 2)
    near = s3d.at(s3d.cylinder(name, shaft_d, shaft_l), rx=90, y=-body_l / 2)
    far = s3d.at(s3d.cylinder(name, 3.33, shaft_l), rx=90, y=body_l / 2 + shaft_l)
    return s3d.join(body, near, far)


def part_b(name, w=249.42, t=25, h=131.83):
    animal = s3d.at(s3d.extrude(name, side_outline(w, h), t, both=True), rx=90, x=-3.4)
    return eye_bore(animal, 10, 48.99, 8.11)


def side_outline(w, h):
    back = [(-120, 34), (-115, 40), (-100, 45), (-70, 48), (-40, 44), (-15, 43)]
    crown = [
        (-15, 43),
        (-13, 46),
        (-18, 55),
        (-18, 58),
        (-4, 56),
        (13, 59),
        (14, 50),
        (15, 44),
        (24, 45),
        (53, 55),
        (76, 61),
        (89, 61),
        (96, 52),
        (108, 37),
        (120, 22),
        (121, 16),
        (116, 12),
        (105, 10),
    ]
    tail = [
        (105, 10),
        (108, -5),
        (109, -20),
        (105, -37),
        (99, -51),
        (92, -60),
        (89, -60),
        (90, -39),
        (92, -17),
        (90, -7),
        (84, -1),
        (67, 0),
        (43, -1),
        (23, -1),
        (13, -4),
        (12, -12),
        (14, -24),
    ]
    outline = s3d.poly(
        [
            (-120, 14),
            (-120, 34),
            s3d.spline(back),
            s3d.spline(crown),
            s3d.spline(tail),
            (14, -65.17),
            (-14, -65.17),
            (-14, -27.17),
            (-57, -27.17),
            (-57, -65.17),
            (-84, -65.17),
            (-84, -27.17),
            s3d.spline([(-84, -27.17), (-99, -28), (-110, -24), (-117, -16), (-120, -6), (-120, 14)]),
        ]
    )
    return outline


def eye_bore(ob, diameter, x, z):
    return s3d.hole(ob, diameter, on=s3d.Frame((x, 0, z), normal=(0, 1, 0), up=(0, 0, 1)))


def pivot_cap(
    name,
    shaft_d=3.3,
    shaft_l=3,
    head_d=4.85,
    head_l=1,
    slot_w=1.2,
    slot_depth=0.6,
    slot_angle=26.5,
    shaft_x=0.02,
    shaft_z=-0.1,
):
    shaft = s3d.at(
        s3d.extrude(name, s3d.circle(shaft_d), shaft_l, both=True), rx=90, y=-head_l / 2, x=shaft_x, z=shaft_z
    )
    head = s3d.at(s3d.extrude("head", s3d.circle(head_d), head_l, both=True), rx=90, y=shaft_l / 2)
    cap = s3d.join(shaft, head)
    return screwdriver_slot(cap, slot_w, head_d, slot_depth, (shaft_l + head_l) / 2, slot_angle)


def screwdriver_slot(cap, width, diameter, depth, face_y, angle):
    frame = s3d.Frame((0, face_y, 0), normal=(0, 1, 0)).turn(rz=angle)
    return s3d.pocket(cap, s3d.rect(width, diameter * 2), depth=depth, on=frame)


def rocker_arm(
    name,
    length=114.59,
    thickness=10,
    height=63.23,
    bore_d=3.3,
    web_top=-12.22,
    web_bottom=-29.32,
    bore_x=-47.09,
    bore_z=-18.61,
):
    h = length / 2
    top = height / 2
    outline = arm_outline(h, top, web_top, web_bottom)
    arm = s3d.at(s3d.extrude(name, outline, thickness, both=True), rx=90)
    return drill_pivot(arm, bore_d, bore_x, bore_z, thickness)


def arm_outline(h, top, upper, lower):
    return s3d.poly(
        [
            (-h + 1, -27),
            s3d.spline(
                [
                    (-h + 1, -27),
                    (-h + 10, -top),
                    (-h + 22, lower - 1),
                    (-18, lower),
                    (5, lower),
                    (19, -28),
                    (31, -27.5),
                    (42, -24),
                    (49, -18),
                    (53, -10),
                    (h, 1),
                ]
            ),
            (h, top),
            (h - 4, 17),
            (h - 14, 3),
            (h - 26, -9.5),
            (15, upper),
            (-26, upper),
            (-34, -11.5),
            s3d.spline([(-34, -11.5), (-43, -8.5), (-50, -9), (-54, -12), (-55, -18), (-h + 1, -27)]),
        ]
    )


def drill_pivot(arm, diameter, x, z, thickness):
    return s3d.hole(arm, diameter, on=s3d.Frame(origin=(x, -thickness / 2, z), normal=(0, -1, 0), up=(0, 0, 1)))
