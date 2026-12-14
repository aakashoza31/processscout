import math
import sand3d as s3d


def folding_screen():
    anchor_pin = anchor_pin_body()
    part_c_body = spinning_body(anchor_pin, "part_c_body", x=-486.8, y=12.5, z=224)
    part_a_body = folding_leaf(part_c_body, "part_a_body", y=-25)
    part_d_body = spinning_body__(part_a_body, "part_d_body", z=-24, rz=-180)
    part_f_body = screen_leaf(part_d_body, "part_f_body", y=-25, z=-200, rx=180, rz=180)
    return s3d.assembly("folding_screen", anchor_pin, part_c_body, part_a_body, part_d_body, part_f_body)


def spinning_body(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    hinge_carrier_body = s3d.at(part_c_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", hinge_carrier_body, frame, kind="continuous")
    return hinge_carrier_body


def folding_leaf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    leaf_body = s3d.at(part_a_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", leaf_body, frame, kind="continuous")
    return leaf_body


def spinning_body__(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    link_body = s3d.at(part_d_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", link_body, frame, kind="continuous")
    return link_body


def screen_leaf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    leaf_body = s3d.at(part_f_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", leaf_body, frame, kind="continuous")
    return leaf_body


def anchor_pin_body():
    pin = rod("pivot_pin_2", d=8, length=74)
    return s3d.group("anchor_pin", s3d.transform(pin, x=-486.8, y=12.5, z=187))


def part_c_body(name):
    piece = s3d.transform(hinge_carrier(f"{name}_piece"), x=16, y=-12.5, z=-11)
    return s3d.group(name, piece)


def part_a_body(name):
    first_leaf_piece = s3d.transform(first_leaf(f"{name}_first_leaf"), x=491, z=-124)
    pivot_pin_piece = s3d.transform(rod(f"{name}_pivot_pin", d=8, length=74), z=-37)
    mounting_wedge_piece = s3d.transform(mounting_wedge(f"{name}_mounting_wedge"), x=977, z=-38)
    dowel_pin_piece = s3d.transform(rod(f"{name}_dowel_pin", d=8, length=40), x=982.18, z=-32)
    return s3d.group(name, first_leaf_piece, pivot_pin_piece, mounting_wedge_piece, dowel_pin_piece)


def part_d_body(name):
    piece = s3d.transform(hinge_link(f"{name}_piece"), y=-12.5, z=1)
    return s3d.group(name, piece)


def part_f_body(name):
    piece = s3d.transform(second_leaf(f"{name}_piece"), x=491, z=-100, rx=180)
    return s3d.group(name, piece)


def first_leaf(name, length=1000, thickness=20, height=200):
    leaf = s3d.extrude(name, s3d.rect(length, thickness), height, both=True)
    s3d.hole(leaf, 8, on=s3d.local(leaf, -491, 0, 75), depth=50)
    return leaf


def rod(name, d, length):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True))


def hinge_carrier(
    name,
    w=70,
    d=63,
    h=22,
    boss_d=38,
    nose_d=25,
    pitch=25,
    bore_d=22,
    gap=10,
    bevel=2,
    web_shift=3.39,
    web_spread=1.74,
    groove=4.5,
):
    left = -w / 2 + boss_d / 2
    right = w / 2 - nose_d / 2
    outline = carrier_outline(left, right, pitch, boss_d, nose_d)
    plate = s3d.extrude(name, outline, h, both=True)
    s3d.chamfer(plate, bevel, edges="top bottom")
    slot = s3d.extrude("middle clearance", s3d.rect(w * 2, d * 2), gap, both=True)
    s3d.cut(plate, slot)
    web = s3d.at(
        s3d.extrude("rear web", s3d.circle(boss_d), gap, both=True),
        on=s3d.grid(1, 2, 0, pitch + 2 * web_spread).move(x=left - web_shift),
    )
    spine = s3d.at(s3d.extrude("spine", s3d.rect(boss_d, pitch + 2 * web_spread), gap, both=True), x=left - web_shift)
    rear = s3d.join(spine, web)
    limit = s3d.extrude("groove limit", s3d.rect(w * 2, d - 2 * groove), gap, both=True)
    s3d.intersect(rear, limit)
    nose = nose_root("nose web", nose_d, gap)
    s3d.at(nose, x=right)
    s3d.join(plate, rear, nose)
    envelope = s3d.extrude("envelope", outline, h, both=True)
    s3d.intersect(plate, envelope)
    carrier_bores(plate, left, pitch, bore_d, w, d, gap)
    return plate


def carrier_outline(left, right, pitch, boss_d, nose_d):
    r = boss_d / 2
    rn = nose_d / 2
    a = math.degrees(math.atan2(-pitch / 2, right - left) + math.acos((r - rn) / math.hypot(right - left, pitch / 2)))
    return s3d.poly(
        [
            s3d.arc(center=(left, pitch / 2), r=r, start=a, end=180),
            (left - r, -pitch / 2),
            s3d.arc(center=(left, -pitch / 2), r=r, start=180, end=360 - a),
            s3d.arc(center=(right, 0), r=rn, start=-a, end=a),
        ]
    )


def nose_root(name, d, gap):
    r = gap / 2
    outer = d / 2 + r
    return s3d.revolve(
        name, s3d.poly([(0, -r), (outer, -r), s3d.arc(center=(outer, 0), r=r, start=270, end=90), (0, r)])
    )


def carrier_bores(ob, left, pitch, bore_d, w, d, gap):
    s3d.hole(ob, bore_d, on=s3d.grid(1, 2, 0, pitch).move(x=left))
    s3d.hole(ob, gap / 2, on=s3d.Frame((-w / 2 + 4, d / 2, 0), normal=(0, 1, 0)))


def hinge_link(name, w=22, length=47, t=2, bore_d=8, pitch=25):
    plate = s3d.at(s3d.extrude(name, s3d.slot(length, w), t), rz=90, z=-1)
    s3d.hole(plate, bore_d, on=s3d.grid(1, 2, 0, pitch))
    return plate


def mounting_wedge(name, w=32, d=24, h=32, t=2, bore_d=8, bore_x=5.18):
    x = w / 2
    z = h / 2
    profile = s3d.poly([(-x, z), (x, z), (x, -z), (x - t, -z), (x - t, z - t), (-x, z - t)])
    body = s3d.at(s3d.extrude(name, profile, d, both=True), rx=90)
    body = add_webs(body, w, d, h, t)
    s3d.hole(body, bore_d, on=s3d.bbox(body, "+Z").move(x=bore_x))
    return body


def add_webs(body, w, d, h, t):
    outline = s3d.poly([(-w / 2, h / 2 - t), (w / 2 - t, h / 2 - t), (w / 2 - t, -h / 2)])
    web = s3d.at(s3d.extrude("web", outline, t, both=True), rx=90, y=(d - t) / 2)
    twin = s3d.transform(s3d.copy(web), mirror="y")
    return s3d.join(body, web, twin)


def second_leaf(name, length=1000, thickness=20, height=200):
    leaf = s3d.extrude(name, s3d.rect(length, thickness), height, both=True)
    bore(leaf, length, height)
    return leaf


def bore(leaf, length, height):
    s3d.hole(leaf, 8, on=(-length / 2 + 9, 0), depth=height / 4)
