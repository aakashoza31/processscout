import math
import sand3d as s3d


def folding_support_arm():
    part_b = part_b_body()
    folding_arm = support_arm(part_b, "folding_arm", x=-121.57, y=-0.64, z=94.62)
    return s3d.assembly("folding_support_arm", part_b, folding_arm)


def support_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    folding_arm = s3d.at(folding_arm_body(name), on=frame)
    s3d.joint(f"{name}_spin", folding_arm, frame, kind="continuous")
    return folding_arm


def part_b_body():
    mounting_bracket_piece = s3d.transform(
        mounting_bracket("mounting_bracket_piece"), x=-127.89, y=-0.02, z=50.8, rz=-5.59
    )
    slotted_arm_piece = s3d.transform(slotted_arm("slotted_arm_2"), x=14.69, y=-8.56, z=53.97)
    return s3d.group("part_b_body", mounting_bracket_piece, slotted_arm_piece)


def folding_arm_body(name):
    slotted_arm_piece = s3d.transform(slotted_arm(f"{name}_slotted_arm"), x=136.26, y=7.94, z=-40.64)
    spacer_block_piece = s3d.transform(block(f"{name}_spacer_block"), x=256.65, z=-22.22)
    pivot_plate_piece_1 = s3d.transform(pivot_plate(f"{name}_pivot_plate_1"), x=6.35, z=1.59)
    pivot_plate_piece_2 = s3d.transform(pivot_plate(f"{name}_pivot_plate_2"), x=6.35, z=-89.22)
    support_bar_piece = s3d.transform(block(f"{name}_support_bar", sx=12.7, sy=12.7, sz=87.63), x=15.88, z=-43.82)
    return s3d.group(
        name, slotted_arm_piece, spacer_block_piece, pivot_plate_piece_1, pivot_plate_piece_2, support_bar_piece
    )


def mounting_bracket(name, w=25.4, d=19.05, h=101.6, bore_d=9.53):
    web_w = w / 4
    flange_w = 3 * w / 4
    plate_t = h / 32
    gap = h * 0.0375
    web = s3d.at(s3d.box("web", web_w, d, h), x=-w / 2 + web_w / 2, z=-h / 2)
    flange = s3d.at(s3d.box("flange", flange_w, d, plate_t), x=w / 2 - flange_w / 2, z=h / 2 - plate_t)
    lower = s3d.transform(s3d.copy(flange), mirror="z")
    inner = s3d.at(s3d.copy(flange), z=h / 2 - 2 * plate_t - gap)
    inner_lower = s3d.transform(s3d.copy(inner), mirror="z")
    part = s3d.join(web, flange, lower, inner, inner_lower)
    x_hole = w / 2 - flange_w / 2
    s3d.hole(
        part,
        bore_d,
        on=[
            (x_hole, 0, h / 2 - plate_t / 2),
            (x_hole, 0, h / 2 - 1.5 * plate_t - gap),
            (x_hole, 0, -h / 2 + plate_t / 2),
            (x_hole, 0, -h / 2 + 1.5 * plate_t + gap),
        ],
    )
    return part


def slotted_arm(name, length=253.47, thickness=3.175, height=87.63):
    half = length / 2
    outline = s3d.poly(
        [
            (-half, 0),
            (-half, height),
            (half, height),
            (half, height / 2),
            (-half + 12.7, 0),
        ]
    )
    arm = s3d.at(
        s3d.extrude(name, outline, thickness, both=True),
        rx=90,
        z=-height / 2,
    )

    window = s3d.poly(
        [
            (-114.04, 14),
            (-114.04, 75),
            (37.84, 75),
            (37.84, 45),
        ]
    )
    window_tool = s3d.at(
        s3d.extrude("window", window, thickness * 2, both=True),
        rx=90,
        z=-height / 2,
    )

    slot_tool = s3d.at(
        s3d.extrude("slot", s3d.slot(50, 6.35), thickness * 2, both=True),
        x=88.635,
        rx=90,
        z=56 - height / 2,
    )
    s3d.cut(arm, window_tool, slot_tool)
    return arm


def block(name, sx=12.7, sy=12.7, sz=50.8):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def pivot_plate(name, w=31.75, d=12.7, t=3.18, bore_d=8.26, bore_x=-6.35):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(plate, bore_d, depth=t, on=(bore_x, 0))
    return plate
