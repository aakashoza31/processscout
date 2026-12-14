import sand3d as s3d
import math


def louver_assembly():
    root_blade = root_blade_body()
    part_a_body = mounting_rail(root_blade, "part_a_body", x=-264.91, y=-6.03, z=49.99)
    near_blade = louver_bank(part_a_body, "near_blade", x=464.88, y=10.55, rx=-180)
    inner_blade = louver_bank(part_a_body, "inner_blade", x=154.96, y=3.52, rx=-180)
    center_blade = louver_bank(part_a_body, "center_blade", x=-154.96, y=-3.52, rx=-180)
    outer_blade = louver_bank(part_a_body, "outer_blade", x=309.92, y=7.03, rx=-180)
    far_blade = louver_bank(part_a_body, "far_blade", x=619.84, y=14.07, rx=-180)
    return s3d.assembly(
        "louver_assembly", root_blade, part_a_body, near_blade, inner_blade, center_blade, outer_blade, far_blade
    )


def mounting_rail(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rail = s3d.at(part_a_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rail, frame, kind="continuous")
    return rail


def louver_bank(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    blade = s3d.at(blade_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", blade, frame, kind="continuous")
    return blade


def root_blade_body():
    piece = louver_blade("louver_blade_1")
    piece = s3d.transform(piece, x=-264.91, y=-6.03, z=199.99, rx=90, ry=0, rz=0)
    return s3d.group("root_blade", piece)


def part_a_body(name):
    piece = part_a(f"{name}_piece")
    piece = s3d.transform(piece, x=264.93, y=6.01, z=-25, rx=0, ry=0, rz=1.3)
    return s3d.group(name, piece)


def blade_body(name):
    piece = louver_blade(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=0, z=-150, rx=90, ry=0, rz=0)
    return s3d.group(name, piece)


def louver_blade(name):
    return s3d.extrude(name, s3d.rect(160.0, 300.0), 3.0, both=True)


def part_a(name, length=1000, depth=25, height=50, bore_d=5):
    bar = s3d.extrude(name, s3d.rect(length, depth), height, both=True)
    s3d.hole(bar, bore_d, depth=height, on=[(355, 0), (-265, 0), (-420, 0), (45, 0), (-110, 0), (200, 0)])
    return bar
