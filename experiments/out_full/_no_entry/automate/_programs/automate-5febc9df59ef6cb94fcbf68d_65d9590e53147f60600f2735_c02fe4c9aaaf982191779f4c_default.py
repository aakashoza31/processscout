import math
import sand3d as s3d


def adjustable_support():
    part_b = part_b_body()
    sliding_carriage = carriage(part_b, "sliding_carriage", y=19.53, z=11.05, rx=-143.13)
    swinging_leg = leg(part_b, "swinging_leg", x=-72.37, y=48.5, z=76.2, ry=-90)
    return s3d.assembly("adjustable_support", part_b, sliding_carriage, swinging_leg)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_carriage = s3d.at(sliding_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", sliding_carriage, frame, kind="prismatic", range=(-93.3, 25))
    return sliding_carriage


def leg(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    swinging_leg = s3d.at(swinging_leg_body(name), on=frame)
    s3d.joint(f"{name}_spin", swinging_leg, frame, kind="continuous")
    return swinging_leg


def part_b_body():
    piece = s3d.transform(support_plate("part_b_body_piece"), x=-0.01, y=-1.28, z=39.07)
    return s3d.group("part_b_body", piece)


def sliding_carriage_body(name):
    piece = s3d.transform(block(f"{name}_piece", 5.08, 1.52, 76.2), z=-0.76, rx=90, rz=90)
    return s3d.group(name, piece)


def swinging_leg_body(name):
    piece = s3d.transform(block(f"{name}_piece", 5.08, 1.52, 76.2), x=-38.1, z=-0.76, rx=90, rz=90)
    return s3d.group(name, piece)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def support_plate(name, length=152.4, width=99.57, height=75.08, thickness=2):
    run = math.hypot(width, height)
    dy = thickness * height / (2 * run)
    dz = thickness * width / (2 * run)
    profile = s3d.poly(
        [
            (-width / 2 - dy, -height / 2 + dz),
            (width / 2 - dy, height / 2 + dz),
            (width / 2 + dy, height / 2 - dz),
            (-width / 2 + dy, -height / 2 - dz),
        ]
    )
    return s3d.extrude(name, profile, length, both=True, on=s3d.Frame(normal=(1, 0, 0)))
