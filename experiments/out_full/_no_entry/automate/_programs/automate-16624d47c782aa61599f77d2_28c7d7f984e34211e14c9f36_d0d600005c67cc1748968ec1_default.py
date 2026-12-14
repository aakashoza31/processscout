import math
import sand3d as s3d


def folding_surface():
    part_a = part_a_body()
    left_wing = wing(part_a, "left_wing", x=-79.96, y=-200.03, z=-0.03, rx=90)
    right_wing = wing(part_a, "right_wing", x=80.04, y=199.97, z=-0.03, rx=90, rz=180)
    return s3d.assembly("folding_surface", part_a, left_wing, right_wing)


def wing(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    role = s3d.at(wing_body(name), on=frame)
    s3d.joint(f"{name}_spin", role, frame, kind="continuous")
    return role


def part_a_body():
    center_panel = s3d.transform(
        block("a_center_panel", sx=160, sy=400, sz=10), x=0.04, y=-0.03, z=4.97, rx=0, ry=0, rz=0
    )
    return s3d.group("part_a_body", center_panel)


def wing_body(name):
    piece = s3d.transform(block(f"{name}_piece", sx=420, sy=400, sz=10), x=-210, y=5, z=-200, rx=90, ry=0, rz=0)
    return s3d.group(name, piece)


def block(name, sx=160, sy=400, sz=10):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)
