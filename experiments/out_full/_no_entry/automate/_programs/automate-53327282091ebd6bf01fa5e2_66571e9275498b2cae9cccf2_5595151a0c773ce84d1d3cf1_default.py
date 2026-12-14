import math
import sand3d as s3d


def standing_balance_trainer():
    part_h = part_h_body()
    rotating_platform = foot_platform(part_h, "rotating_platform", x=0.22, y=-20.57, z=33.99, rx=-180, rz=-177.71)
    return s3d.assembly("standing_balance_trainer", part_h, rotating_platform)


def foot_platform(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_foot_platform = s3d.at(rotating_platform_body(f"{name}_rotating_foot_platform"), on=frame)
    s3d.joint("rotating_platform_spin", rotating_foot_platform, frame, kind="continuous")
    return rotating_foot_platform


def part_h_body():
    front_base_rail_piece = s3d.transform(block("front_base_rail_piece", 445, 60, 12), x=-22.28, y=207.47, z=5.99)
    turntable_disc_piece = s3d.transform(turntable_disc("turntable_disc_piece"), x=0.22, y=-20.57, z=28.99)
    handle_crossbar_piece = s3d.transform(handle_crossbar("handle_crossbar_piece"), x=0.02, y=206.52, z=1074.64)
    left_support_handle_piece = s3d.transform(
        left_support_handle("left_support_handle_piece"), x=130.1, y=-0.89, z=556.17
    )
    right_support_handle_piece = s3d.transform(
        right_support_handle("right_support_handle_piece"), x=-130.06, y=-0.89, z=556.17
    )
    rear_base_rail_piece = s3d.transform(block("rear_base_rail_piece", 490, 60, 12), x=0.22, y=-207.53, z=6)
    platform_upright_piece = s3d.transform(platform_upright("platform_upright_piece"), x=0.22, y=-0.03, z=542.99)
    support_mounting_block_piece = s3d.transform(
        block("support_mounting_block_piece", 45, 60, 12), x=222.72, y=207.47, z=5.99
    )
    return s3d.group(
        "part_h_body",
        front_base_rail_piece,
        turntable_disc_piece,
        handle_crossbar_piece,
        left_support_handle_piece,
        right_support_handle_piece,
        rear_base_rail_piece,
        platform_upright_piece,
        support_mounting_block_piece,
    )


def rotating_platform_body(name):
    rotating_platform_piece = s3d.transform(rotating_foot_platform(f"{name}_piece"), y=-9.08, z=-12.5)
    return s3d.group(name, rotating_platform_piece)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def turntable_disc(name):
    return s3d.at(s3d.extrude(name, s3d.circle(305.0), 10.0, both=True))


def handle_crossbar(name):
    return s3d.at(s3d.extrude(name, s3d.circle(20.0), 75.0, both=True), ry=90)


def left_support_handle(
    name,
    width=235.17,
    depth=439.82,
    height=1086.96,
    rod_d=25,
    bore_d=22,
    bend_r=100,
    foot_length=100,
    grip_length=107.5,
):
    x = width / 2 - rod_d - 2.745
    y = (depth - rod_d) / 2
    z = height / 2 - rod_d
    bottom = -height / 2
    path = [(x, -y, bottom), (x, -y, bottom + foot_length), (x, y, z), (x - bend_r - grip_length, y, z)]
    return bent_tube(name, path, rod_d, bore_d, bend_r)


def bent_tube(name, path, diameter, bore, radius):
    tube = s3d.wire(name, path, diameter, fillet=radius)
    return s3d.shell(tube, (diameter - bore) / 2, open="start end")


def rotating_foot_platform(name, w=362.44, d=381.85, t=25):
    outline = s3d.poly(
        [
            (0, -d / 2),
            (w * 0.31, -d * 0.42),
            (w / 2, d * 0.20),
            (w * 0.43, d * 0.37),
            (0, d / 2),
            (-w * 0.43, d * 0.37),
            (-w / 2, d * 0.20),
            (-w * 0.31, -d * 0.42),
        ],
        fillet=28,
    )
    return s3d.extrude(name, outline, t, both=True)


def right_support_handle(
    name, width=235.17, depth=439.82, height=1086.96, diameter=25, bore=22, bend_radius=100, foot=100, grip=107.5
):
    x = -89.84
    y = (depth - diameter) / 2
    top = 518.48
    bottom = -height / 2
    path = [(x, -y, bottom), (x, -y, bottom + foot), (x, y, top), (x + bend_radius + grip, y, top)]
    return right_support_handle_bent_tube(name, path, diameter, bore, bend_radius)


def right_support_handle_bent_tube(name, path, diameter, bore, radius):
    outer = s3d.wire(name, path, diameter, fillet=radius)
    inner = s3d.wire("inside", path, bore, fillet=radius)
    return s3d.cut(outer, inner)


def platform_upright(name, width=400, depth=475, height=1062):
    plate_t = 12
    tube_d = 25
    bore_d = 22
    tube_h = height - plate_t
    base = s3d.extrude(name, s3d.rect(width, depth), plate_t, both=True)
    base = s3d.at(base, z=-height / 2 + plate_t / 2)
    post_y = depth / 2 - 30
    post_z = -height / 2 + plate_t
    post = s3d.at(s3d.cylinder("post", tube_d, tube_h), y=post_y, z=post_z)
    s3d.join(base, post)
    s3d.hole(base, bore_d, depth=tube_h, on=base.face("top").move(y=post_y))
    return base
