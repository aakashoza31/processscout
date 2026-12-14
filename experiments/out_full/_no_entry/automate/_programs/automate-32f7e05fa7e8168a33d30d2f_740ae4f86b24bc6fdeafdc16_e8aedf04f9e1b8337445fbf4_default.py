import math
import sand3d as s3d


def perforated_fixture():
    fixture_base = fixture_base_body()
    pin_carriage = carriage(fixture_base, "pin_carriage", x=48.95, y=28.92, z=60.28)
    return s3d.assembly("perforated_fixture", fixture_base, pin_carriage, pin_carriage=pin_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pin_carriage = s3d.at(pin_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", pin_carriage, frame, kind="prismatic", range=(-39.4, 0))
    return pin_carriage


def fixture_base_body():
    part_a_piece = s3d.transform(part_a("part_a"), x=0.05, y=0.02, z=2.53, rx=0, ry=0, rz=0)
    perforated_plate_piece = s3d.transform(
        perforated_plate("perforated_plate"), x=0.05, y=0.02, z=22.53, rx=0, ry=0, rz=0
    )
    return s3d.group("fixture_base", part_a_piece, perforated_plate_piece)


def pin_carriage_body(name):
    piece = s3d.transform(locating_pin(f"{name}_piece"), x=0, y=0, z=1, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def part_a(name, w=138, d=97, t=5):
    outer = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    inner = s3d.extrude("opening", s3d.rect(w - 10, d - 10), t * 2, both=True)
    return s3d.cut(outer, inner)


def perforated_plate(name, w=127.76, d=85.6, h=45, bore_d=11.7):
    wall = 4
    top = 5
    body = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    cavity = s3d.at(s3d.extrude("cavity", s3d.rect(w - 2 * wall, d - 2 * wall), h - top), z=-h / 2)
    body = s3d.cut(body, cavity)
    deck = s3d.Frame((0, 0, h / 2))
    s3d.hole(body, bore_d, depth=top, on=s3d.grid(6, 4, 19.5, 19.5, on=deck))
    return body


def locating_pin(name, shaft_d=10.8, shaft_l=35.6, head_d=14.8, head_l=3):
    shaft_center = 1
    head_center = 20.3
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True), z=shaft_center)
    head = s3d.at(s3d.extrude("head", s3d.circle(head_d), head_l, both=True), z=head_center)
    end = s3d.at(s3d.sphere("end", shaft_d), z=shaft_center - shaft_l / 2 - shaft_d / 2)
    s3d.join(shaft, head, end)
    return shaft
