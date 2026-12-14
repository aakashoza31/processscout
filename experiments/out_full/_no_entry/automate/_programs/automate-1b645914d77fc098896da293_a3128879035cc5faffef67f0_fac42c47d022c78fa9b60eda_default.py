import math
import sand3d as s3d


def pivoting_floor_stand():
    part_c = part_c_body()
    part_b_body = spinning_body(part_c, "part_b_body", x=-120.08, y=241.96, z=1450.48)
    part_a_body = spinning_body_(part_b_body, "part_a_body", x=-12.7, ry=90, rz=180)
    part_d_body = spinning_body__(part_a_body, "part_d_body", x=-150.29, y=240.96, rz=-68.35)
    part_e_body = spinning_body___(part_a_body, "part_e_body", x=-386.94, y=988.71, z=-12.7, rz=-68.35)
    return s3d.assembly("pivoting_floor_stand", part_c, part_b_body, part_a_body, part_d_body, part_e_body)


def spinning_body(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(part_b_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def spinning_body_(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(part_a_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def spinning_body__(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(part_d_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def spinning_body___(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(part_e_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def part_c_body():
    piece = s3d.at(support_base("part_c_body_piece"), x=-0.02, y=52.55, z=38.19, rz=32.37)
    return s3d.group("part_c_body", piece)


def part_b_body(name):
    piece = s3d.transform(upright_post(f"{name}_piece"), z=-687.07)
    return s3d.group(name, piece)


def part_a_body(name):
    piece = s3d.transform(upper_link(f"{name}_piece"), x=-228.11, y=493.13, z=-12.7, ry=90, rz=-158.35)
    return s3d.group(name, piece)


def part_d_body(name):
    piece = s3d.transform(pivot_wheel(f"{name}_piece"), z=-12.7, rx=90, rz=-21.65)
    return s3d.group(name, piece)


def part_e_body(name):
    piece = s3d.transform(link_bracket(f"{name}_piece"), x=-39.34, y=15.61, ry=90, rz=-111.65)
    return s3d.group(name, piece)


def upper_link(name, length=1092.2, rod_d=50.8, lug_d=50.8, bore_d=25.4):
    rod = s3d.at(s3d.extrude(name, s3d.circle(rod_d), length, both=True), y=-3.6, z=-30.11, rx=90)
    mid = s3d.at(s3d.extrude("middle_lug", s3d.circle(lug_d), 25.4, both=True), y=263.1, z=20.69, ry=90)
    s3d.cut(mid, s3d.at(s3d.extrude("middle_bore_tool", s3d.circle(bore_d), 40, both=True), y=263.1, z=20.69, ry=90))
    end = s3d.at(s3d.extrude("end_lug", s3d.circle(lug_d), 25.4, both=True), y=-542.5, z=28.03, ry=90)
    s3d.cut(end, s3d.at(s3d.extrude("end_bore_tool", s3d.circle(bore_d), 40, both=True), y=-547.02, z=28.03, ry=90))
    tip = s3d.at(s3d.sphere("tip", rod_d), y=542.5, z=-rod_d / 2)
    return s3d.join(rod, mid, end, tip)


def upright_post(name, width=127, depth=127, height=1424.94):
    stem_w = width / 5
    stem_d = depth * 2 / 5
    foot_h = height / 15
    head_d = stem_d
    head_z = height / 2 - 25.4
    foot = s3d.revolve(
        name + "_foot",
        [
            (0, -height / 2),
            (width / 2, -height / 2),
            (width * 0.42, -height / 2 + foot_h * 0.3),
            (stem_d / 2, -height / 2 + foot_h),
            (0, -height / 2 + foot_h),
        ],
    )
    stem = s3d.at(
        s3d.extrude(name + "_stem", s3d.circle(stem_d), height - foot_h - head_d / 2, both=True), x=-stem_w / 2
    )
    stem = s3d.at(stem, z=foot_h / 2 - head_d / 4)
    lug = s3d.at(s3d.cylinder(name + "_lug", head_d, stem_w), x=-stem_w / 2, z=head_z, ry=90)
    neck = s3d.at(
        s3d.extrude(name + "_neck", s3d.rect(stem_w, stem_d), head_d / 2), x=-stem_w / 2, z=head_z - head_d / 2
    )
    post = s3d.join(foot, stem, lug, neck)
    s3d.hole(post, 25.4, on=s3d.Frame((-stem_w / 2, 0, head_z), normal=(1, 0, 0)), depth=stem_w)
    return post


def support_base(
    name,
    w=1703.48,
    d=794.47,
    h=76.29,
    rod_d=50.8,
    cross_length=984.75,
    rear_y=280.44,
    tip_y=142.67,
    end_x=817.57,
    end_y=-363.03,
):
    zc = -h / 2 + rod_d / 2
    half = cross_length / 2
    web = s3d.at(
        s3d.extrude(
            name, s3d.poly([(-half, rear_y), (half, rear_y), (rod_d, tip_y), (-rod_d, tip_y)]), rod_d, both=True
        ),
        z=zc,
    )
    cross = brace_rod("cross", (-half, rear_y), (half, rear_y), rod_d, zc)
    side = brace_rod("leg", (-end_x, end_y), (-half, rear_y), rod_d, zc)
    side2 = s3d.transform(s3d.copy(side), mirror="x")
    diag = brace_rod("rim", (-half, rear_y), (-rod_d, tip_y), rod_d, zc)
    diag2 = s3d.transform(s3d.copy(diag), mirror="x")
    s3d.join(web, cross, side, side2, diag, diag2)
    cap = s3d.at(s3d.sphere("corner", rod_d), x=-half, y=rear_y, z=zc - rod_d / 2)
    s3d.join(web, cap, s3d.transform(s3d.copy(cap), mirror="x"))
    add_mount(web, rod_d, h, tip_y, rear_y)
    return web


def brace_rod(name, a, b, d, z):
    length = math.hypot(b[0] - a[0], b[1] - a[1])
    angle = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
    return s3d.at(
        s3d.extrude(name, s3d.circle(d), length, both=True),
        x=(a[0] + b[0]) / 2,
        y=(a[1] + b[1]) / 2,
        z=z,
        ry=90,
        rz=angle,
    )


def add_mount(ob, d, h, front, back):
    y = (front + back) / 2
    s3d.join(ob, s3d.at(s3d.cylinder("mount", d * 2, h - d), y=y, z=-h / 2 + d))
    return ob


def pivot_wheel(name, diameter=101.6, width=50.8, hub_d=25.4, flange_t=3.175):
    wheel_depth = width / 2
    outer_r = diameter / 2
    core_r = (diameter - hub_d) / 2
    hub_r = hub_d / 2
    outline = s3d.poly(
        [
            (0, -wheel_depth),
            (hub_r, -wheel_depth),
            (hub_r, 0),
            (outer_r, 0),
            (outer_r, flange_t),
            (core_r, flange_t),
            (core_r, wheel_depth - flange_t),
            (outer_r, wheel_depth - flange_t),
            (outer_r, wheel_depth),
            (0, wheel_depth),
        ]
    )
    return s3d.at(s3d.revolve(name, outline), rx=90)


def link_bracket(name, w=101.6, d=110.04, t=25.4, eye_y=-27.53, shoulder_y=10.57, rail_length=44.45, rim=5.08):
    r = t / 2
    x = w / 2 - r
    back = d / 2
    profile = s3d.poly(
        [
            (-w / 2, shoulder_y + r),
            (w / 2, shoulder_y + r),
            (w / 2, shoulder_y),
            s3d.arc(center=(x, shoulder_y), r=r, start=0, end=-90),
            s3d.arc(center=(x, shoulder_y - t), r=r, start=90, end=180),
            (t, eye_y),
            s3d.arc(center=(0, eye_y), r=t, start=0, end=-180),
            (-t, shoulder_y - t),
            s3d.arc(center=(-x, shoulder_y - t), r=r, start=0, end=90),
            s3d.arc(center=(-x, shoulder_y), r=r, start=270, end=180),
        ]
    )
    web = s3d.extrude(name, profile, t, both=True)
    web = round_web(web, r)
    web = eye_bore(web, t, eye_y, rim)
    rail = s3d.at(side_rail(t, rail_length), x=-x, y=back, rx=90)
    twin = s3d.transform(s3d.copy(rail), mirror="x")
    bridge = s3d.at(s3d.extrude("bridge", s3d.circle(t), w - t * 2, both=True), y=back - r, ry=90)
    return s3d.join(web, rail, twin, bridge)


def round_web(ob, r):
    return s3d.fillet(ob, r * 0.999, edges="top bottom")


def eye_bore(ob, d, y, r):
    ob = s3d.hole(ob, d, on=(0, y))
    half = d / 2
    section = s3d.poly(
        [
            (0, -d),
            (half + r, -d),
            (half + r, -half),
            s3d.arc(center=(half + r, -half + r), r=r, start=270, end=180),
            (half, half - r),
            s3d.arc(center=(half + r, half - r), r=r, start=180, end=90),
            (half + r, d),
            (0, d),
        ]
    )
    return s3d.cut(ob, s3d.at(s3d.revolve("rounded_entrances", section), y=y))


def side_rail(d, length):
    r = d / 2
    return s3d.extrude(
        "rail", s3d.poly([(0, -r), (r, -r), (r, r), (0, r), s3d.arc(center=(0, 0), r=r, start=90, end=270)]), length
    )
