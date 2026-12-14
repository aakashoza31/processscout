import sand3d as s3d
import math


def folding_ladder():
    part_a = part_a_body()
    part_a_b_body = ladder(part_a, "part_a_b_body", x=-30.6, y=-65.56, z=97.63, rx=-165.5, ry=8.29, rz=170.44)
    return s3d.assembly("folding_ladder", part_a, part_a_b_body)


def ladder(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(part_a_b_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def part_a_body():
    ladder_panel_1 = s3d.transform(
        ladder_panel("part_a_body_ladder_panel_1"), x=-20.01, y=98.96, z=94.58, rx=0, ry=0, rz=0
    )
    ladder_panel_2 = s3d.transform(
        ladder_panel("part_a_body_ladder_panel_2"), x=-23.25, y=-33.99, z=94.13, rx=-7.89, ry=6.77, rz=81.27
    )
    return s3d.group("part_a_body", ladder_panel_1, ladder_panel_2)


def part_a_b_body(name):
    piece = s3d.transform(ladder_panel(f"{name}_piece"), x=-32.19, y=2.5, z=-4.47, rx=180, ry=-7.91, rz=0)
    return s3d.group(name, piece)


def ladder_panel(name, w=90, t=5, h=180):
    rail_w = t
    inset = w / 6
    bottom_x = w / 2
    top_x = inset + rail_w / 2
    rail_profile = s3d.poly(
        [(-bottom_x, -h / 2), (-bottom_x + rail_w, -h / 2), (-top_x + rail_w, h / 2), (-top_x, h / 2)]
    )
    left = s3d.at(s3d.extrude("rail", rail_profile, t, both=True), rx=90)
    rung_h = h / 18
    rung_parts = []
    for z in (-60, -30, 0, 30, 60):
        half = w / 2 - inset * (z + h / 2) / h - rail_w
        spread = inset * rung_h / (2 * h)
        profile = s3d.poly(
            [
                (-half - spread, -rung_h / 2),
                (half + spread, -rung_h / 2),
                (half - spread, rung_h / 2),
                (-half + spread, rung_h / 2),
            ]
        )
        rung_parts.append(s3d.at(s3d.extrude("rung", profile, t, both=True), rx=90, z=z))
    right = s3d.transform(s3d.copy(left), mirror="x")
    return s3d.join(left, right, *rung_parts)
