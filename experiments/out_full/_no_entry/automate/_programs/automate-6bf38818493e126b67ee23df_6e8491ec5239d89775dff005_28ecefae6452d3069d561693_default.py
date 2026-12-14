import math
import sand3d as s3d


def hand_crank():
    crank_support = crank_support_body()
    crank_arm = arm(crank_support, "crank_arm", x=44.96, y=7.02, z=35.39, rx=-100, ry=-45)
    return s3d.assembly("hand_crank", crank_support, crank_arm)


def arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    crank_arm = s3d.at(crank_arm_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", crank_arm, frame, kind="continuous")
    return crank_arm


def crank_support_body():
    mount = s3d.transform(crank_mount("crank_mount_piece"), x=69.21, y=-27.94, z=68.36, rx=9.85, ry=-44.14, rz=166)
    grip = s3d.transform(grip_shaft("grip_shaft_piece"), x=41.89, y=-17.6, z=38.46, rx=-7.05, ry=0, rz=-7.11)
    return s3d.group("crank_support", mount, grip)


def crank_arm_body(name):
    piece = s3d.transform(crank_handle(f"{name}_piece"), x=-45.81, y=-64, z=-10, rx=90, ry=0, rz=-47.05)
    return s3d.group(name, piece)


def crank_mount(
    name,
    width=50,
    depth=29,
    height=135.06,
    plate_t=15,
    rim=2.5,
    shaft_d=18,
    shaft_l=100,
    top_width=30,
    shoulder=4.53,
    axle_z=-40.47,
    rounding=5,
    bore_d=8,
    tip_d=15,
    tip_l=4,
):
    r = width / 2
    back = -depth / 2
    front = back + plate_t
    outline = s3d.poly(
        [
            (-top_width / 2, shoulder),
            (top_width / 2, shoulder),
            (r, axle_z),
            s3d.arc(center=(0, axle_z), r=r, start=0, end=-180),
            (-top_width / 2, shoulder),
        ],
        fillet=rounding,
    )
    body = s3d.at(s3d.extrude(name, outline, plate_t), rx=90, y=front)
    body = round_plate(body, rounding)
    body = s3d.hole(body, width - 2 * rim, on=s3d.Frame((0, back, axle_z), (0, -1, 0)), depth=plate_t - rounding)
    shaft = s3d.at(
        s3d.extrude("upright", s3d.circle(shaft_d), shaft_l, both=True), y=front - 1, z=height / 2 - shaft_l / 2
    )
    boss = front_boss("boss", front, depth / 2 - tip_l, axle_z, rounding)
    tip = s3d.at(s3d.extrude("tip", s3d.circle(tip_d), tip_l), rx=-90, y=depth / 2 - tip_l, z=axle_z)
    body = s3d.join(body, shaft, boss, tip)
    return s3d.hole(body, bore_d, on=s3d.Frame((0, depth / 2, axle_z), (0, 1, 0)))


def round_plate(ob, r):
    return s3d.fillet(ob, r, edges="bottom")


def front_boss(name, front, end, z, r):
    p = s3d.poly(
        [
            (0, front),
            (3 * r, front),
            s3d.arc(center=(3 * r, front + r), r=r, start=270, end=180),
            (2 * r, end),
            (0, end),
        ]
    )
    return s3d.at(s3d.revolve(name, p), rx=-90, z=z)


def grip_shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(8.0), 50.0, both=True), rx=90)


def crank_handle(
    name,
    height=202.82,
    width=76.85,
    depth=44,
    stem_d=22,
    stem_length=100,
    hub_x=-15.63,
    hub_z=-77.14,
    hub_d=40,
    rim_d=45,
    bore_d=8,
):
    bend_z = hub_z + 13 + stem_length
    bend_r = width / 2 - hub_x
    stem = s3d.at(s3d.cylinder(name, stem_d, stem_length), x=hub_x, z=bend_z - stem_length)
    bend = s3d.wire("bend", s3d.arc(center=(width / 2, bend_z), r=bend_r, start=180, end=90), stem_d)
    bend = s3d.at(bend, rx=90)
    hub = make_hub(hub_d, rim_d, depth, bore_d)
    hub = s3d.at(hub, x=hub_x, z=hub_z)
    return s3d.join(stem, bend, hub)


def make_hub(d, rim_d, depth, bore_d):
    body = s3d.revolve(
        "hub",
        s3d.poly(
            [
                (0, -20),
                (d / 2, -20),
                (d / 2, -15),
                (rim_d / 2, -15),
                (rim_d / 2, -12),
                (d / 2, -12),
                (d / 2, -9),
                (d / 2 - 5, -4),
                (10, -2),
                (10, 10),
                (0, 10),
            ]
        ),
    )
    body = s3d.at(body, rx=-90)
    s3d.hole(body, bore_d, on=s3d.Frame((0, -20, 0), normal=(0, -1, 0)))
    s3d.hole(body, 30, depth=3, on=s3d.Frame((15, -20, -15), normal=(0, -1, 0)))
    return body
