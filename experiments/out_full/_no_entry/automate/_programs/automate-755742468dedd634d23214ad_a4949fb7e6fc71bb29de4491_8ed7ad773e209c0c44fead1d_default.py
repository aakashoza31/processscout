import math
import sand3d as s3d


def ratchet_mechanism():
    fixed_stack = fixed_stack_body()
    rotating_wheel = wheel(fixed_stack, "rotating_wheel", y=0.01, z=2.98, rz=58.86)
    return s3d.assembly("ratchet_mechanism", fixed_stack, rotating_wheel)


def wheel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_wheel = s3d.at(rotating_wheel_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_wheel, frame, kind="continuous")
    return rotating_wheel


def fixed_stack_body():
    gear_sector_piece = s3d.transform(gear_sector("fixed_stack_gear_sector"), x=0, y=28.17, z=4.48, rx=0, ry=0, rz=0)
    spacer_washer_piece = s3d.transform(
        spacer_washer("fixed_stack_spacer_washer"), x=0, y=0.01, z=7.48, rx=0, ry=0, rz=0
    )
    retaining_ring_piece = s3d.transform(
        retaining_ring("fixed_stack_retaining_ring"), x=0, y=-7.13, z=4.48, rx=0, ry=0, rz=0
    )
    backing_plate_piece = s3d.transform(
        backing_plate("fixed_stack_backing_plate"), x=0, y=0.01, z=1.48, rx=0, ry=0, rz=0
    )
    return s3d.group("fixed_stack", gear_sector_piece, spacer_washer_piece, retaining_ring_piece, backing_plate_piece)


def rotating_wheel_body(name):
    piece = s3d.transform(ratchet_wheel(f"{name}_piece"), x=0, y=0, z=1.5, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def gear_sector(name, width=61.28, depth=23.67, thickness=3, radius=40, center_y=-28.16):
    outline = s3d.poly(
        [
            s3d.arc(center=(0, center_y), r=radius, start=40, end=140),
            (-23.0, -8.59),
            (-12.8, -6.43),
            (-15.0, -2.11),
            (-4.46, -3.26),
            (-5.18, 1.48),
            (4.46, -3.12),
            (5.18, 1.48),
            (12.51, -6.14),
            (15.10, -2.11),
            (19.27, -11.75),
        ]
    )
    return s3d.extrude(name, outline, thickness, both=True)


def spacer_washer(name):
    ob = s3d.extrude(name, s3d.circle(80.0), 3.0, both=True)
    s3d.hole(ob, 50.0)
    return s3d.at(ob)


def ratchet_wheel(name, d=60, t=3, teeth=18, tooth_depth=5):
    root = d / 2 - tooth_depth
    wheel = s3d.extrude(name, s3d.polygon(teeth, 2 * root), t, both=True)
    return add_teeth(wheel, root, d / 2, t, teeth)


def add_teeth(wheel, root, tip, thickness, count):
    angle = math.radians(360 / count)
    profile = s3d.poly([(0, 0), (root * math.cos(angle), -root * math.sin(angle)), (tip, 0)])
    tooth = s3d.extrude("tooth", profile, thickness, both=True)
    return s3d.join(wheel, s3d.at(tooth, on=s3d.ring(count, 0)))


def retaining_ring(name, outer_d=80, inner_d=61, thickness=3, cy=7.14, bore_offset=-0.46, opening_angle=100):
    ring = s3d.extrude(name, s3d.circle(outer_d), thickness, both=True)
    ring = s3d.at(ring, y=cy)
    ring = bore(ring, inner_d, bore_offset, cy)
    ring = opening(ring, outer_d, thickness, cy, opening_angle)
    return ring


def bore(part, diameter, x, y):
    return s3d.hole(part, diameter, on=s3d.Frame((x, y, 0)))


def opening(part, diameter, thickness, cy, angle):
    reach = diameter
    spread = reach * math.tan(math.radians(angle / 2))
    profile = s3d.poly([(0, cy), (spread, cy + reach), (-spread, cy + reach)])
    tool = s3d.extrude("opening", profile, thickness * 2, both=True)
    return s3d.cut(part, tool)


def backing_plate(name):
    return s3d.at(s3d.extrude(name, s3d.circle(80.0), 3.0, both=True))
