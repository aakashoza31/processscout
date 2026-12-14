import math
import sand3d as s3d


def eccentric_clamp_handle():
    pivot_bolt_mount = pivot_bolt_mount_body()
    lever_arm = clamp_handle(pivot_bolt_mount, "lever_arm", x=-22, y=17.2, z=2.5)
    clamping_stud_carrier = clamping_stud(pivot_bolt_mount, "clamping_stud_carrier", x=-22, y=-13.53, z=9, rx=90)
    washer_stack = stack(clamping_stud_carrier, "washer_stack", z=-9)
    return s3d.assembly("eccentric_clamp_handle", pivot_bolt_mount, lever_arm, clamping_stud_carrier, washer_stack)


def clamp_handle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    lever_arm = s3d.at(lever_arm_body(name), on=frame)
    s3d.joint(f"{name}_spin", lever_arm, frame, kind="continuous")
    return lever_arm


def clamping_stud(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    clamping_stud_carrier = s3d.at(clamping_stud_carrier_body(name), on=frame)
    s3d.joint(f"{name}_spin", clamping_stud_carrier, frame, kind="continuous")
    return clamping_stud_carrier


def stack(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    washer_stack = s3d.at(washer_stack_body(name), on=frame)
    s3d.joint(f"{name}_slide", washer_stack, frame, kind="prismatic", range=(-12.5, 28.1))
    return washer_stack


def pivot_bolt_mount_body():
    bolt = s3d.transform(pivot_axle_bolt("pivot_bolt_mount_piece"), x=-22, y=17.2, z=9, ry=90)
    return s3d.group("pivot_bolt_mount", bolt)


def lever_arm_body(name):
    piece = s3d.transform(eccentric_handle(f"{name}_piece"), x=22.78, y=-1, z=6.5)
    return s3d.group(name, piece)


def clamping_stud_carrier_body(name):
    piece = s3d.transform(threaded_stud(f"{name}_piece"), z=-13.5, rx=-90)
    return s3d.group(name, piece)


def washer_stack_body(name):
    flat = s3d.transform(flat_washer(f"{name}_flat_washer"), z=-11.25, rx=-90)
    pressure = s3d.transform(pressure_washer(f"{name}_pressure_washer"), z=-13.05, rx=-90)
    return s3d.group(name, flat, pressure)


def eccentric_handle(
    name, w=59.05, d=13.5, h=18, eye_x=-22.78, eye_d=13.5, bore_d=8.1, fork_end=-16.58, cheek=3.8, fork_h=13
):
    outline = s3d.poly(
        [
            (eye_x, -eye_d / 2),
            s3d.arc(center=(eye_x, 0), r=eye_d / 2, start=270, end=90),
            s3d.spline(
                [(eye_x, eye_d / 2), (-16, 4.5), (-10, 4.1), (-4, 5), (4, 6.4), (12, 6.5), (20, 5.5), (27.8, 3.7)]
            ),
            s3d.arc(center=(27.8, 2), r=1.7, start=90, end=-90),
            s3d.spline(
                [(27.8, 0.3), (20, 2), (12, 2.7), (4, 2.4), (-4, 0.5), (-12, -1), (-17, -3.6), (eye_x, -eye_d / 2)]
            ),
        ]
    )
    grip = s3d.extrude(name, outline, h, both=True)
    grip = height_envelope(grip, w, h, fork_h)
    grip = fork_detail(grip, eye_x, bore_d, fork_end, fork_h, cheek, d, w)
    return grip


def height_envelope(ob, w, h, fork_h):
    profile = s3d.poly(
        [
            (-w / 2, -fork_h / 2),
            (-6, -fork_h / 2),
            s3d.spline(
                [
                    (-6, -fork_h / 2),
                    (0, -7),
                    (8, -h / 2),
                    (19, -h / 2),
                    (25, -7.8),
                    (w / 2, 0),
                    (25, 7.8),
                    (19, h / 2),
                    (8, h / 2),
                    (0, 7),
                    (-6, fork_h / 2),
                ]
            ),
            (-w / 2, fork_h / 2),
        ]
    )
    tool = s3d.extrude("height", profile, w, both=True)
    tool = s3d.at(tool, rx=90)
    return s3d.intersect(ob, tool)


def fork_detail(ob, eye_x, bore_d, fork_end, fork_h, cheek, d, w):
    gap = fork_h - 2 * cheek
    tool = s3d.extrude("fork opening", s3d.rect(w, d * 2), gap, both=True)
    tool = s3d.at(tool, x=fork_end - w / 2)
    ob = s3d.cut(ob, tool)
    return s3d.hole(ob, bore_d, on=(eye_x, 1))


def flat_washer(name, outer_d=15.4, thickness=3.2, bore_d=5.3):
    plate_t = thickness * 0.7 / 3.2
    rim_t = thickness - plate_t
    plate = s3d.extrude(name, s3d.circle(outer_d), plate_t, both=True)
    s3d.hole(plate, bore_d)
    plate = s3d.at(plate, rx=90, y=-1.25)
    rim = s3d.extrude("rim", s3d.circle(outer_d), rim_t, both=True)
    s3d.hole(rim, 14)
    rim = s3d.at(rim, rx=90, y=0.35)
    s3d.join(plate, rim)
    return plate


def pivot_axle_bolt(name, length=13, diameter=8, bore_d=4.46, end_diameter=7.58):
    shaft = s3d.extrude(name, s3d.circle(diameter), length, both=True)
    s3d.chamfer(shaft, (diameter - end_diameter) / 2, edges="top bottom", angle=45)
    shaft = s3d.transform(shaft, ry=90)
    return cross_bore(shaft, bore_d)


def cross_bore(shaft, diameter):
    return s3d.hole(shaft, diameter, on=s3d.bbox(shaft, "+Y"))


def threaded_stud(name, body_d=5.01, body_l=36.01, tip_d=4, tip_l=9.19):
    body = s3d.at(s3d.extrude("body", s3d.circle(body_d), body_l, both=True), rx=90, y=-4.5)
    tip = s3d.at(s3d.extrude("tip", s3d.circle(tip_d), tip_l, both=True), rx=90, y=18.1)
    return s3d.join(body, tip)


def pressure_washer(
    name,
    outer_d=15.39,
    thickness=4,
    bore_d=5.5,
    rear_d=14,
    rear_land=0.81,
    groove_d=3,
    groove_offset=2.6,
    saddle_d=15,
    saddle_offset=8.2,
    rim_round=0.5,
):
    back = -thickness / 2
    shoulder = back + rim_round + rear_land
    profile = s3d.poly(
        [
            (0, back),
            (rear_d / 2 - rim_round, back),
            s3d.tangent_arc((rear_d / 2, back + rim_round)),
            (rear_d / 2, shoulder),
            s3d.tangent_arc((rear_d / 2 + rim_round, shoulder + rim_round)),
            (outer_d / 2, thickness / 2),
            (0, thickness / 2),
        ]
    )
    washer = s3d.revolve(name, profile)
    washer = s3d.at(washer, rx=90)
    washer = s3d.transform(washer, mirror="y")
    washer = central_bore(washer, bore_d)
    washer = saddle(washer, saddle_d, saddle_offset, outer_d)
    washer = rear_groove(washer, groove_d, groove_offset)
    return washer


def central_bore(ob, diameter):
    return s3d.hole(ob, diameter, on=s3d.Frame(normal=(0, 1, 0)))


def saddle(ob, diameter, offset, span):
    tool = s3d.at(s3d.extrude("saddle", s3d.circle(diameter), span * 2, both=True), y=offset)
    return s3d.cut(ob, tool)


def rear_groove(ob, diameter, offset):
    return s3d.hole(ob, diameter, on=s3d.Frame((0, -offset, 0), normal=(1, 0, 0)))
