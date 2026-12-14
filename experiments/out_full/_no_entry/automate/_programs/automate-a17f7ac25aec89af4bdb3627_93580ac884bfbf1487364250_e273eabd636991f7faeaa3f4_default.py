import sand3d as s3d
import math


def universal_joint():
    drive_yoke = drive_yoke_body()
    spider_assembly = spider(drive_yoke, "spider_assembly", x=0.64, y=-25.42, z=44.8, rx=-90)
    driven_yoke = spinning_yoke(spider_assembly, "driven_yoke", x=0.69, y=-44.44, z=25.4, rx=90, ry=-21.34, rz=0.89)
    return s3d.assembly("universal_joint", drive_yoke, spider_assembly, driven_yoke)


def spider(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    spider_assembly = s3d.at(spider_assembly_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", spider_assembly, frame, kind="continuous")
    return spider_assembly


def spinning_yoke(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    driven_yoke = s3d.at(driven_yoke_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", driven_yoke, frame, kind="continuous")
    return driven_yoke


def drive_yoke_body():
    trunnion_pin_1 = s3d.transform(trunnion_pin("trunnion_pin_1"), x=0.64, y=27.29, z=44.8, rx=0, ry=0, rz=0)
    yoke_1 = s3d.transform(yoke("yoke_1"), x=52.07, y=-0.02, z=44.8, rx=90, ry=0, rz=90)
    trunnion_pin_4 = s3d.transform(trunnion_pin("trunnion_pin_4"), x=0.64, y=-27.32, z=44.8, rx=0, ry=0, rz=0)
    return s3d.group("drive_yoke", trunnion_pin_1, yoke_1, trunnion_pin_4)


def spider_assembly_body(name):
    universal_cross_piece = s3d.transform(
        universal_cross(f"{name}_universal_cross"), x=0, y=0, z=25.4, rx=90, ry=0, rz=-89.11
    )
    bushing_1 = s3d.transform(bushing(f"{name}_bushing_1"), x=0.51, y=-33.02, z=25.4, rx=0, ry=0, rz=0.89)
    bushing_2 = s3d.transform(bushing(f"{name}_bushing_2"), x=0, y=0, z=-7.62, rx=90, ry=0, rz=0)
    bushing_3 = s3d.transform(bushing(f"{name}_bushing_3"), x=-0.51, y=33.02, z=25.4, rx=0, ry=0, rz=0.89)
    bushing_4 = s3d.transform(bushing(f"{name}_bushing_4"), x=0, y=0, z=58.42, rx=90, ry=0, rz=0)
    return s3d.group(name, universal_cross_piece, bushing_1, bushing_2, bushing_3, bushing_4)


def driven_yoke_body(name):
    trunnion_pin_1 = s3d.transform(trunnion_pin(f"{name}_trunnion_pin_1"), x=0, y=0, z=-17.14, rx=90, ry=0, rz=0)
    trunnion_pin_2 = s3d.transform(trunnion_pin(f"{name}_trunnion_pin_2"), x=0, y=0, z=-71.76, rx=90, ry=0, rz=0)
    yoke_piece = s3d.transform(yoke(f"{name}_yoke"), x=-48.32, y=17.63, z=-44.45, rx=0, ry=-90, rz=-20.05)
    return s3d.group(name, trunnion_pin_1, trunnion_pin_2, yoke_piece)


def universal_cross(name, shaft_d=25.4, shaft_l=25.4, bore_d=12.7):
    cross = s3d.at(s3d.extrude(name, s3d.circle(shaft_d), 2 * shaft_l, both=True), ry=90)
    other = s3d.at(s3d.extrude("transverse", s3d.circle(shaft_d), 2 * shaft_l, both=True), rx=90)
    cross = s3d.join(cross, other)
    cross = cross_bores(cross, bore_d, shaft_l)
    return cross


def cross_bores(part, diameter, length):
    s3d.hole(part, diameter, on=s3d.Frame((length, 0, 0), normal=(1, 0, 0)))
    s3d.hole(part, diameter, on=s3d.Frame((0, length, 0), normal=(0, 1, 0)))
    return part


def trunnion_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(12.7), 34.29, both=True), rx=90)


def bushing(name):
    ob = s3d.extrude(name, s3d.circle(19.05), 15.24, both=True)
    s3d.hole(ob, 12.7)
    return s3d.at(ob, rx=90)


def yoke(
    name,
    w=88.9,
    d=50.8,
    h=153.67,
    inner_d=50.8,
    shaft_d=30.48,
    hole_d=19.05,
    pitch=69.85,
    crown=-13.34,
    pin_z=-51.44,
    stem_l=48.41,
):
    bottom = -h / 2
    outer_r = w / 2
    inner_r = inner_d / 2
    wall = (w - inner_d) / 2
    body = s3d.at(s3d.cylinder(name, w, d), y=d / 2, z=crown, rx=90)
    leg = s3d.extrude("leg", s3d.rect(wall, d), crown - bottom, both=True)
    leg = s3d.at(leg, x=-pitch / 2, z=(bottom + crown) / 2)
    other = s3d.transform(s3d.copy(leg), mirror="x")
    s3d.join(body, leg, other)
    opening = s3d.extrude("opening", s3d.rect(inner_d, d + 2), crown - bottom, both=True)
    opening = s3d.at(opening, z=(bottom + crown) / 2)
    s3d.cut(body, opening)
    s3d.hole(body, inner_d, on=s3d.Frame((0, -d / 2, crown), (0, -1, 0)))
    round_fork_ends(body, w, d, crown + outer_r, pin_z)
    stem = s3d.at(s3d.cylinder("stem", shaft_d, stem_l), z=h / 2 - stem_l)
    s3d.join(body, stem)
    pin_bores(body, hole_d, pitch, pin_z)
    return body


def round_fork_ends(ob, width, depth, top, pin_z):
    profile = s3d.poly(
        [
            (-depth / 2, top),
            (-depth / 2, pin_z),
            s3d.arc(center=(0, pin_z), r=depth / 2, start=180, end=360),
            (depth / 2, top),
        ]
    )
    envelope = s3d.extrude("rounded ends", profile, width, on=s3d.Frame((-width / 2, 0, 0), (1, 0, 0), up=(0, 0, 1)))
    return s3d.intersect(ob, envelope)


def pin_bores(ob, diameter, pitch, height):
    return s3d.hole(ob, diameter, on=s3d.Frame((-pitch, 0, height), (-1, 0, 0)))
