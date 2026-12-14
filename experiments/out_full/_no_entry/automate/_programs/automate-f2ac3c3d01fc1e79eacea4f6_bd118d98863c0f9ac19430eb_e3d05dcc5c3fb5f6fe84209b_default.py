import sand3d as s3d
import math


def adjustable_support_post():
    part_c = part_c_body()
    swivel_mount = mount(part_c, "swivel_mount", x=0.05, y=-0.03, z=105.81)
    return s3d.assembly("adjustable_support_post", part_c, swivel_mount)


def mount(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    swivel_mount = s3d.at(swivel_mount_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", swivel_mount, frame, kind="continuous")
    return swivel_mount


def part_c_body():
    adjustment_nut_piece = s3d.transform(
        adjustment_nut("part_c_body_adjustment_nut"), x=0.05, y=-0.03, z=119.27, rx=180
    )
    support_post_piece = s3d.transform(support_post("part_c_body_support_post"), x=0.05, y=-0.03, z=594.19)
    mounting_flange_piece_1 = s3d.transform(
        mounting_flange("part_c_body_mounting_flange_1"), x=0.05, y=-0.03, z=1015.39
    )
    mounting_flange_piece_2 = s3d.transform(
        mounting_flange("part_c_body_mounting_flange_2"), x=0.05, y=-0.03, z=1015.39
    )
    guide_bushing_piece = s3d.transform(guide_bushing("part_c_body_guide_bushing"), x=0.05, y=-0.03, z=172.99, rx=180)
    return s3d.group(
        "part_c_body",
        adjustment_nut_piece,
        support_post_piece,
        mounting_flange_piece_1,
        mounting_flange_piece_2,
        guide_bushing_piece,
    )


def swivel_mount_body(name):
    swivel_mount_piece = s3d.transform(swivel_bracket(f"{name}_piece"), z=-52.38, ry=-90, rz=180)
    return s3d.group(name, swivel_mount_piece)


def swivel_bracket(name, w=106.82, d=101.6, h=160.78, shaft_d=31.75, shaft_l=71.44):
    xlo = -w / 2
    xweb = -28.01
    xinner = -23.82
    zedge = h / 2
    flange = 4.19
    profile = s3d.poly(
        [
            (xlo, -zedge),
            (xinner, -zedge),
            (xinner, zedge),
            (xlo, zedge),
            (xlo, zedge - flange),
            (xweb, zedge - flange),
            (xweb, -zedge + flange),
            (xlo, -zedge + flange),
        ]
    )
    plate = s3d.at(s3d.extrude("plate", profile, d, both=True), rx=90)
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True), x=14.28, ry=90)
    s3d.join(plate, shaft)
    return plate


def adjustment_nut(name, diameter=54.99, height=26.99, bore_d=27.04, major_d=31.75, flats=47.62, pitch=3.175):
    nut = s3d.extrude(name, s3d.polygon(6, diameter), height, both=True)
    nut = s3d.at(nut, rz=30)
    nut = end_bevels(nut, diameter, flats, height)
    nut = threaded_bore(nut, bore_d, major_d, height, pitch)
    return s3d.at(nut, z=-0.04)


def end_bevels(nut, diameter, flats, height):
    depth = (diameter - flats) / (2 * math.tan(math.radians(60)))
    top = s3d.at(s3d.cone("bevel", diameter, depth, d2=flats), z=height / 2 - depth)
    bottom = s3d.transform(s3d.copy(top), mirror="z")
    middle = s3d.extrude("envelope", s3d.circle(diameter), height - 2 * depth, both=True)
    return s3d.intersect(nut, s3d.join(middle, top, bottom))


def threaded_bore(nut, minor, major, height, pitch):
    nut = s3d.hole(nut, minor)
    tool = s3d.at(s3d.thread("thread_cutter", major, height + 2 * pitch, pitch), z=-height / 2 - pitch)
    nut = s3d.cut(nut, tool)
    nut = s3d.hole(nut, minor, csk=(major, 90), on=s3d.bbox(nut, "+Z"))
    return s3d.hole(nut, minor, csk=(major, 90), on=s3d.bbox(nut, "-Z"))


def support_post(name):
    ob = s3d.extrude(name, s3d.circle(50.8), 914.4, both=True)
    s3d.hole(ob, 42.42)
    return s3d.at(ob)


def mounting_flange(name, w=101.6, d=101.6, h=80.39):
    plate_t = h - 76.2
    boss_d = 59.18
    bore_d = 50.8
    hole_d = 9.53
    overlap = 0.2
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, d), plate_t, both=True), z=38.1)
    boss = s3d.at(s3d.extrude("boss", s3d.circle(boss_d), 76.2 + overlap, both=True), z=-2.1 + overlap / 2)
    flange = s3d.join(plate, boss)
    s3d.hole(flange, bore_d, depth=76.2, on=flange.face("bottom"))
    s3d.hole(flange, hole_d, depth=plate_t, on=(-38.1, 38.1))
    return flange


def guide_bushing(
    name,
    outer_d=59.18,
    height=80.39,
    bore_d=31.75,
    bore_length=54.99,
    cavity_d=50.8,
    cavity_length=76.2,
    shaft_d=40.34,
    shaft_length=50.8,
):
    outer = s3d.extrude(name, s3d.circle(outer_d), height, both=True)
    cavity = s3d.at(s3d.extrude("cavity", s3d.circle(cavity_d), cavity_length, both=True), z=-2.1)
    outer = s3d.cut(outer, cavity)
    shaft = s3d.at(s3d.extrude("inner_shaft", s3d.circle(shaft_d), shaft_length, both=True), z=10.6)
    s3d.join(outer, shaft)
    s3d.hole(outer, bore_d)
    return outer
