import math
import sand3d as s3d


def rotary_indexing_fixture():
    fixture_base = fixture_base_body()
    rotating_head = head(fixture_base, "rotating_head", x=0.01, y=-0.03, z=30.03)
    return s3d.assembly("rotary_indexing_fixture", fixture_base, rotating_head)


def head(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotary_head = s3d.at(rotating_head_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotary_head, frame, kind="continuous")
    return rotary_head


def fixture_base_body():
    indexing_plate_piece = indexing_plate("indexing_plate_piece")
    indexing_plate_piece = s3d.transform(indexing_plate_piece, x=0.01, y=-0.03, z=13.03)
    return s3d.group("fixture_base", indexing_plate_piece)


def rotating_head_body(name):
    rotating_head_piece = rotary_head(f"{name}_piece")
    rotating_head_piece = s3d.transform(rotating_head_piece, x=0, y=0, z=-6.25, rz=-90)
    return s3d.group(name, rotating_head_piece)


def indexing_plate(name, width=250, depth=250, thickness=15, bore_d=10, pitch=80):
    plate = s3d.extrude(name, s3d.rect(width, depth, r=6), thickness, both=True)
    recess_d = pitch * 0.52
    recess_depth = thickness / 5
    frames = s3d.grid(3, 3, pitch, pitch)
    plate = s3d.pocket(plate, s3d.rect(recess_d, recess_d), depth=recess_depth, on=frames.move(z=thickness / 2))
    s3d.hole(plate, bore_d, depth=thickness * 0.8, on=frames.move(z=thickness / 2))
    return plate


def rotary_head(
    name,
    width=31,
    height=47.5,
    body_width=25,
    flange_t=5,
    shaft_d=10,
    shaft_length=12.5,
    port=10,
    pilot=4,
    top_bore=8,
):
    top = height / 2
    body_bottom = -flange_t / 4
    flange_bottom = body_bottom - flange_t
    head = s3d.at(s3d.extrude(name, s3d.rect(body_width, body_width), body_width), z=body_bottom)
    flange = s3d.at(s3d.extrude("flange", s3d.rect(width, width, r=1), flange_t), z=flange_bottom)
    shaft = s3d.at(s3d.cylinder("shaft", shaft_d, shaft_length), z=flange_bottom - shaft_length)
    s3d.chamfer(shaft, 0.5, edges="bottom")
    tang = s3d.at(s3d.box("drive", pilot / 2, pilot / 2, flange_t), z=-top)
    s3d.join(head, flange, shaft, tang)
    radial_ports(head, body_width, port, pilot, top - body_width / 2 - flange_t / 2)
    top_ports(head, top, top_bore, pilot)
    return head


def radial_ports(ob, width, diameter, pilot, z):
    for frame in s3d.ring(4, width / 2, on=s3d.Frame((0, 0, z))):
        face = frame.turn(ry=90)
        s3d.hole(ob, diameter, depth=5, on=face)
        s3d.hole(ob, pilot, depth=width / 2, on=face)


def top_ports(ob, top, diameter, pilot):
    frame = s3d.Frame((0, 0, top)).turn(rz=36.87)
    s3d.hole(ob, diameter, depth=pilot, on=s3d.grid(2, 1, 10, on=frame))
    s3d.hole(ob, pilot, depth=pilot * 2, on=s3d.grid(2, 1, 10, on=frame))
