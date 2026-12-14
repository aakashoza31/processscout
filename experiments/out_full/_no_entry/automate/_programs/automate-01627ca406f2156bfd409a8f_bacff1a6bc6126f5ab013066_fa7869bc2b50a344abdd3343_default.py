import math
import sand3d as s3d


def bolt_and_nut():
    bolt_mount = bolt_mount_body()
    nut_carriage = nut(bolt_mount, "nut_carriage", x=0.05, y=0.72, z=6.86, rx=90, ry=-1.92)
    return s3d.assembly("bolt_and_nut", bolt_mount, nut_carriage)


def nut(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    nut_carriage = s3d.at(nut_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", nut_carriage, frame, kind="prismatic", range=(-6.8, 2.1))
    s3d.joint(f"{name}_spin", nut_carriage, frame, kind="continuous")
    return nut_carriage


def bolt_mount_body():
    hex_bolt_piece = hex_bolt("hex_bolt_piece")
    hex_bolt_piece = s3d.transform(hex_bolt_piece, x=0.05, y=-0.02, z=6.86, rx=0, ry=0, rz=0)
    return s3d.group("bolt_mount", hex_bolt_piece)


def nut_carriage_body(name):
    nut_carriage_piece = hex_nut(f"{name}_piece")
    nut_carriage_piece = s3d.transform(nut_carriage_piece, x=0, y=0, z=3.05, rx=-90, ry=0, rz=0)
    return s3d.group(name, nut_carriage_piece)


def hex_bolt(
    name,
    head_w=10.27,
    head_l=3.17,
    shaft_d=6.07,
    shaft_l=12.06,
    pitch=0.8,
    tip_d=4.8,
    recess_d=9.8,
    recess_t=1.27,
    recess_x=0.12,
    recess_y=11.73,
    front=8,
):
    shoulder = front - head_l
    head = s3d.extrude(name, s3d.polygon(6, head_w), head_l, both=True)
    head = s3d.at(head, rx=90, y=front - head_l / 2)
    shaft = male_thread(shaft_d, shaft_l, pitch)
    shaft = s3d.at(shaft, rx=90, y=shoulder)
    tip = s3d.at(s3d.cone("tip", shaft_d, (shaft_d - tip_d) / 2, d2=tip_d), rx=90, y=shoulder - shaft_l)
    head = s3d.join(head, shaft, tip)
    return mill_recess(head, recess_d, recess_t, recess_x, recess_y)


def male_thread(diameter, length, pitch):
    ridge = s3d.thread("shaft", diameter, length, pitch)
    core = s3d.cylinder("root", diameter - pitch / 2, length)
    return s3d.join(ridge, core)


def mill_recess(ob, diameter, thickness, x, y):
    return s3d.hole(ob, diameter, depth=thickness, on=s3d.Frame((x, y, thickness / 2)))


def hex_nut(
    name,
    diameter=12.85,
    thickness=6.35,
    bore=6.05,
    offset=0.127,
    pitch=0.8,
    face_diameter=9.65,
    mouth=7.06,
    cone_angle=63.43,
):
    radius = diameter / 2
    face_radius = face_diameter / 2
    run = (radius - face_radius) / math.tan(math.radians(cone_angle))
    body = s3d.extrude(name, s3d.polygon(6, diameter), thickness, both=True)
    limit = s3d.revolve(
        "end_chamfers",
        [
            (0, -thickness / 2),
            (face_radius, -thickness / 2),
            (radius, -thickness / 2 + run),
            (radius, thickness / 2 - run),
            (face_radius, thickness / 2),
            (0, thickness / 2),
        ],
    )
    body = s3d.intersect(body, limit)
    body = bore_and_thread(body, bore, mouth, thickness, pitch)
    return s3d.at(body, rx=90, y=offset)


def bore_and_thread(body, bore, mouth, thickness, pitch):
    s3d.hole(body, bore, on=body.face("top"), csk=(mouth, 90))
    s3d.hole(body, bore, on=body.face("bottom"), csk=(mouth, 90))
    cutter = s3d.at(
        s3d.thread("internal_thread", bore + pitch, thickness + 2 * pitch, pitch),
        z=-thickness / 2 - pitch / 2,
    )
    return s3d.cut(body, cutter)
