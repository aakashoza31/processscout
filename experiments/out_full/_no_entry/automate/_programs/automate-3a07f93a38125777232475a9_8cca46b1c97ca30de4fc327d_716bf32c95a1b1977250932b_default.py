import math
import sand3d as s3d


def folding_table():
    part_a = part_a_body()
    part_b_body = spinning_body(part_a, "part_b_body", x=-223.7, y=-150, z=178.9, rx=-90, ry=-39.95)
    part_c_body = spinning_body_(part_a, "part_c_body", x=-239.75, y=168, z=198.07, rx=-90, ry=-39.95)
    return s3d.assembly("folding_table", part_a, part_b_body, part_c_body)


def spinning_body(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(part_b_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def spinning_body_(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(part_c_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def part_a_body():
    support_arm_1 = s3d.transform(support_arm("support_arm_1"), x=-167.55, y=-159, z=111.86, rx=180, ry=39.95, rz=180)
    support_arm_2 = s3d.transform(support_arm("support_arm_2"), x=-167.55, y=159, z=111.86, rx=180, ry=39.95, rz=180)
    return s3d.group("part_a_body", support_arm_1, support_arm_2)


def part_b_body(name):
    piece = s3d.transform(tabletop(f"{name}_piece"), x=184, y=154.09, z=150, rx=90, ry=0, rz=39.95)
    return s3d.group(name, piece)


def part_c_body(name):
    piece = s3d.transform(pivot_rod(f"{name}_piece"), x=0, y=0, z=-168, rx=90, ry=0, rz=0)
    return s3d.group(name, piece)


def support_arm(name, width=44, thickness=18, height=254.89, large_bore=21, small_bore=10):
    half = width / 2
    bottom = -height / 2
    top = height / 2
    profile = s3d.poly(
        [
            (-half, bottom),
            (half, bottom),
            (half, top - 10),
            (12, top),
            (-12, top - 10),
            (-half, top - 20),
        ]
    )
    arm = s3d.at(s3d.extrude(name, profile, thickness, both=True), rx=90)
    s3d.hole(arm, large_bore, on=s3d.Frame((0, 0, bottom + 15), normal=(0, 1, 0)))
    s3d.hole(arm, small_bore, on=s3d.Frame((0, 0, bottom + 40), normal=(0, 1, 0)))
    return arm


def tabletop(name, w=500, d=300, t=25, bore_d=10, inset=10):
    top = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    left = s3d.Frame((-w / 2 + inset, 0, 0), normal=(0, 1, 0))
    right = s3d.Frame((w / 2 - inset, 0, 0), normal=(0, 1, 0))
    s3d.hole(top, bore_d, on=[left, right])
    return top


def pivot_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(21.0), 336.0, both=True), rx=90)
