import math
import sand3d as s3d


def lever_mechanism():
    base = base_body()
    part_b_body = lever(base, "part_b_body", x=-0.02, y=-0.05, z=98.87)
    return s3d.assembly("lever_mechanism", base, part_b_body)


def lever(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_b_body = s3d.at(
        part_b_body_fn(
            f"{name}",
        ),
        on=frame,
    )
    s3d.joint(f"{name}_slide", part_b_body, frame, kind="prismatic", range=(-19.1, 0))
    s3d.joint(f"{name}_spin", part_b_body, frame, kind="continuous")
    return part_b_body


def base_body():
    support_block_piece = s3d.transform(support_block("support_block_piece"), x=-0.02, y=-0.05, z=14.95, rz=31.09)
    return s3d.group("base", support_block_piece)


def part_b_body_fn(name):
    part_b_piece = s3d.transform(part_b(f"{name}_piece"), z=-39.92, rz=-90)
    return s3d.group(name, part_b_piece)


def support_block(name, d=57.74, h=30, opening=10.1, bore_d=20, bore_depth=6):
    body = s3d.extrude(name, s3d.polygon(6, d), h, both=True)
    square_recess(body, opening)
    underside_bore(body, bore_d, bore_depth)
    return body


def square_recess(body, width):
    return s3d.pocket(body, s3d.rect(width, width), depth=width, on=body.face("top"))


def underside_bore(body, diameter, depth):
    return s3d.hole(body, diameter, depth=depth, on=body.face("bottom"))


def part_b(name, w=57.76, d=50.02, h=79.87, lug=9.8):
    bottom = -h / 2
    base = bottom + lug
    body = hex_band(name, base, -18, w / 2, 28)
    for z0, z1, r0, r1 in [
        (-18, -10, 28, 26),
        (-10, 0, 26, 21),
        (0, 10, 21, 18.2),
        (10, 20, 18.2, 17.5),
        (20, 30, 17.5, 10),
        (30, 35, 10, 8.5),
        (35, 38, 8.5, 7),
        (38, h / 2, 7, 4.5),
    ]:
        s3d.join(body, hex_band("shoulder", z0, z1, r0, r1))
    stem = s3d.at(s3d.extrude("lug", s3d.rect(lug, lug), lug), z=bottom)
    return s3d.join(body, stem)


def hex_band(name, z0, z1, r0, r1):
    angle = math.degrees(math.atan((r0 - r1) * math.sqrt(3) / 2 / (z1 - z0)))
    return s3d.at(s3d.extrude(name, s3d.polygon(6, 2 * r0), z1 - z0, taper=angle), z=z0)
