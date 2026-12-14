import sand3d as s3d
import math


def bench_press():
    frame_ = frame_body()
    part_a_body = lever(frame_, "part_a_body", x=-139.79, y=25.01, z=32.7, rx=90, ry=-0.53)
    part_c_body = shaft(frame_, "part_c_body", x=116.21, y=0.01, z=145.43, ry=-90)
    part_b_body = nut(part_c_body, "part_b_body", z=240, rx=180, rz=-90)
    upper_washer = washer(part_c_body, "upper_washer", z=240)
    lower_washer = washer(part_c_body, "lower_washer", z=210, rx=-180)
    part_e_body = sleeve(lower_washer, "part_e_body", z=-1.5)
    return s3d.assembly(
        "bench_press", frame_, part_a_body, part_c_body, part_b_body, upper_washer, lower_washer, part_e_body
    )


def lever(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    f = s3d.local(parent, x, y, z, rx, ry, rz)
    ob = s3d.at(part_a_body_fn(f"{name}_body"), on=f)
    s3d.joint(f"{name}_spin", ob, f, kind="continuous")
    return ob


def shaft(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    f = s3d.local(parent, x, y, z, rx, ry, rz)
    ob = s3d.at(part_c_body_fn(f"{name}_body"), on=f)
    s3d.joint(f"{name}_spin", ob, f, kind="continuous")
    return ob


def nut(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    f = s3d.local(parent, x, y, z, rx, ry, rz)
    ob = s3d.at(part_b_body_fn(f"{name}_body"), on=f)
    s3d.joint(f"{name}_spin", ob, f, kind="continuous")
    return ob


def washer(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    f = s3d.local(parent, x, y, z, rx, ry, rz)
    ob = s3d.at(washer_body_fn(f"{name}_body"), on=f)
    s3d.joint(f"{name}_spin", ob, f, kind="continuous")
    return ob


def sleeve(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    f = s3d.local(parent, x, y, z, rx, ry, rz)
    ob = s3d.at(part_e_body_fn(f"{name}_body"), on=f)
    s3d.joint(f"{name}_spin", ob, f, kind="continuous")
    return ob


def frame_body():
    return s3d.group("frame", part_f("frame_piece"))


def part_a_body_fn(name):
    return s3d.group(name, s3d.transform(part_a(f"{name}_piece"), y=475, z=25, ry=-90, rz=-90))


def part_c_body_fn(name):
    return s3d.group(name, s3d.transform(part_c(f"{name}_piece"), z=105, rx=-90))


def part_b_body_fn(name):
    return s3d.group(name, s3d.transform(part_b(f"{name}_piece"), z=-4))


def washer_body_fn(name):
    return s3d.group(name, s3d.transform(thrust_washer(f"{name}_piece"), z=-0.02, rx=180))


def part_e_body_fn(name):
    return s3d.group(name, s3d.transform(part_e(f"{name}_piece"), z=-13.5))


def part_a(name, width=50, depth=25, length=1000):
    wall = 3
    half_w = width / 2
    half_d = depth / 2
    inner = half_w - wall
    lip = 15 * width / 50
    profile = s3d.poly(
        [
            (-half_w, -half_d),
            (half_w, -half_d),
            (half_w, half_d),
            (lip, half_d),
            (lip, half_d - wall),
            (inner, half_d - wall),
            (inner, -half_d + wall),
            (-inner, -half_d + wall),
            (-inner, half_d - wall),
            (-lip, half_d - wall),
            (-lip, half_d),
            (-half_w, half_d),
        ]
    )
    return s3d.extrude(name, profile, length, both=True)


def part_b(name, width=17.01, depth=15.02, height=8, bore_d=10):
    x = width / 2
    y = depth / 2
    flat = x / 2
    profile = s3d.poly([(flat, y), (-flat, y), (-x, 0), (-flat, -y), (flat, -y), (x, 0)], fillet=0.8)
    body = s3d.extrude(name, profile, height, both=True)
    s3d.hole(body, bore_d)
    s3d.fillet(body, 1.2, edges="top bottom")
    return body


def part_c(name, main_d=20, main_l=255, main_y=22.5, mid_d=14, mid_l=30, mid_y=-120, tip_d=10, tip_l=15, tip_y=-142.5):
    main = s3d.at(s3d.extrude(name, s3d.circle(main_d), main_l, both=True), rx=90, y=main_y)
    mid = s3d.at(s3d.extrude("mid", s3d.circle(mid_d), mid_l, both=True), rx=90, y=mid_y)
    tip = s3d.at(s3d.extrude("tip", s3d.circle(tip_d), tip_l, both=True), rx=90, y=tip_y)
    return s3d.join(main, mid, tip)


def thrust_washer(name, outer_d=58.05, bore_d=14, thickness=2.778):
    r_outer = outer_d / 2
    r_bore = bore_d / 2
    r_web = 24.12
    z_top = 2.962
    z_inner = z_top - 1.5
    z_low = z_top - thickness
    profile = [
        (r_bore, z_inner),
        (r_web, z_inner),
        (r_outer, z_low),
        (r_outer - 2.05, z_low + 0.89),
        (r_outer - 0.52, z_low + 0.67),
        (r_outer - 0.52, z_top),
        (r_bore, z_top),
    ]
    return s3d.transform(s3d.revolve(name, profile), z=-1.48)


def part_e(name):
    ob = s3d.extrude(name, s3d.circle(20.0), 27.0, both=True)
    s3d.hole(ob, 16.0)
    return s3d.at(ob)


def part_f(name, w=242, d=200, h=170, t=2, bend=4.3, deck_z=36, side_y=76, rear_x=-82, tab_x=-44, hole_d=6.5):
    end_x = w / 2 - t / 2
    bottom = -h / 2
    top = h / 2
    deck = s3d.at(
        s3d.extrude(name, s3d.rect(end_x - tab_x, d - 2 * (d / 2 - side_y)), t, both=True),
        x=(end_x + tab_x) / 2,
        z=deck_z,
    )
    side = side_wall("side", rear_x, end_x, side_y, deck_z - t / 2, bottom, t)
    side2 = s3d.transform(s3d.copy(side), mirror="y")
    back = s3d.at(
        s3d.extrude("back", s3d.rect(t, side_y - 26), deck_z - t / 2 - bottom, both=True),
        x=rear_x,
        y=(side_y + 26) / 2,
        z=(deck_z - t / 2 + bottom) / 2,
    )
    back2 = s3d.transform(s3d.copy(back), mirror="y")
    flange = mount_flange("mount", -w / 2, rear_x, 26, bottom, deck_z - t / 2, t, hole_d)
    flange2 = s3d.transform(s3d.copy(flange), mirror="y")
    tab = upright("upright", tab_x, side_y - bend, deck_z + t / 2, top, t, hole_d)
    tab2 = upright("upright_end", end_x, side_y - bend, deck_z + t / 2, top, t, hole_d)
    foot = foot_pair("foot", rear_x + bend, end_x - bend, side_y, d / 2, bottom, t)
    foot2 = s3d.transform(s3d.copy(foot), mirror="y")
    return s3d.transform(s3d.join(deck, side, side2, back, back2, flange, flange2, tab, tab2, foot, foot2), x=-39, z=85)


def side_wall(name, x0, x1, y, z0, z1, t):
    span = x1 - x0
    profile = s3d.poly(
        [
            (x0, z0),
            (x1, z0),
            (x1, z1),
            (x1 - span / 8, z1),
            (x1 - span / 4, z0 - 25),
            (x0 + span / 4, z0 - 25),
            (x0 + span / 8, z1),
            (x0, z1),
        ]
    )
    return s3d.at(s3d.extrude(name, profile, t, both=True), rx=90, y=y)


def mount_flange(name, x0, x1, y, z0, z1, t, hole_d):
    ob = s3d.extrude(name, s3d.rect(x1 - x0, z1 - z0, r=8), t, both=True)
    ob = s3d.at(ob, rx=90, x=(x0 + x1) / 2, y=y, z=(z0 + z1) / 2)
    return s3d.hole(
        ob, hole_d, on=s3d.grid(1, 2, 0, 60, on=s3d.Frame(((x0 + x1) / 2, y + t / 2, (z0 + z1) / 2), normal=(0, 1, 0)))
    )


def upright(name, x, half, z0, z1, t, hole_d):
    profile = s3d.poly(
        [
            (-half, z0),
            (half, z0),
            (half, z1 - 10),
            s3d.tangent_arc((half - 10, z1)),
            (20, z1),
            (20, z1 - 20),
            s3d.arc(center=(0, z1 - 20), r=20, start=0, end=-180),
            (-20, z1),
            (-half + 10, z1),
            s3d.tangent_arc((-half, z1 - 10)),
        ]
    )
    ob = s3d.at(s3d.extrude(name, profile, t, both=True), rx=90, rz=90, x=x)
    return s3d.hole(ob, hole_d, on=s3d.grid(2, 1, 80, on=s3d.Frame((x + t / 2, 0, z1 - 20), normal=(1, 0, 0))))


def foot_pair(name, x0, x1, y0, y1, z, t):
    length = 24
    ob = s3d.at(s3d.extrude(name, s3d.rect(length, y1 - y0, r=4), t), x=x0 + length / 2, y=(y0 + y1) / 2, z=z)
    other = s3d.at(s3d.copy(ob), x=x1 - length / 2)
    return s3d.join(ob, other)
