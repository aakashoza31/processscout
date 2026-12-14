import math
import sand3d as s3d


def part_a_assembly():
    ring = ring_body()
    pin = spinning_pin(ring, "pin", z=25)
    return s3d.assembly("part_a_assembly", ring, pin)


def spinning_pin(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pin = s3d.at(pin_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", pin, frame, kind="continuous")
    return pin


def ring_body():
    part = s3d.transform(part_a("part_a_piece"), x=0, y=0, z=27.82, rx=-90, ry=0, rz=135.19)
    return s3d.group("ring", part)


def pin_body(name):
    piece = s3d.transform(rotating_pin(f"{name}_piece"), x=0.4, y=0.5, z=-12.5, rx=-90, ry=0, rz=0)
    return s3d.group(name, piece)


def part_a(
    name,
    ring_d=66.46,
    thickness=27.56,
    wall_radius=7.94,
    bore_d=14.28,
    bolt_radius=46.42,
    slot_low=-3.42,
    slot_high=2.82,
):
    body = s3d.at(s3d.torus(name, ring_d, thickness), rx=90, y=thickness / 2)
    cavity = s3d.at(s3d.torus("cavity", ring_d, wall_radius * 2), rx=90, y=wall_radius)
    body = s3d.cut(body, cavity)
    body = open_inner_slot(body, ring_d, slot_low, slot_high)
    return rim_bores(body, bore_d, bolt_radius)


def open_inner_slot(body, diameter, low, high):
    return s3d.hole(body, diameter, depth=high - low, on=s3d.Frame((0, high, 0), normal=(0, 1, 0)))


def rim_bores(body, diameter, radius):
    frames = s3d.ring(7, radius, start=90, on=s3d.Frame((0, 0, 0), normal=(0, -1, 0)))
    return s3d.hole(body, diameter, on=frames)


def rotating_pin(name, width=20.14, length=25, height=18.13, nose=8, relief_d=4.73):
    pin = s3d.loft(
        name,
        s3d.station(-length / 2, nose, nose, y=0.5, n=2),
        s3d.station(0, (width + nose) / 2, (height + nose) / 2, y=0.5 / 2, n=8),
        s3d.station(length / 2, width, height, n=100),
    )
    pin = s3d.at(pin, rx=-90)
    return nose_relief(pin, relief_d, length, -0.4, -0.5)


def nose_relief(pin, diameter, length, x, z):
    tool = s3d.at(s3d.sphere("relief", diameter), x=x, y=-length / 2, z=z - diameter / 2)
    return s3d.cut(pin, tool)
