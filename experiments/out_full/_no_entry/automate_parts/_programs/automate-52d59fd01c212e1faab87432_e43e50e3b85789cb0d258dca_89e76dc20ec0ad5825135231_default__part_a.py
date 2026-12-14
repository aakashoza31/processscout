import math

import sand3d as s3d


def part_a_alone():
    b0 = part_a_body()
    return s3d.assembly("part_a_alone", b0)


def part_a_body():
    return s3d.group(
        "part_a_body",
        s3d.transform(part_a("part_a"), x=0, y=0, z=50.88, rx=0, ry=0, rz=0),
    )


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
