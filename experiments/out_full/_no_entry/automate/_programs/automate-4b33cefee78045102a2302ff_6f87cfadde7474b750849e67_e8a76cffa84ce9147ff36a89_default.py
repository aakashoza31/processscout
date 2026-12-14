import sand3d as s3d
import math


def adjustable_workbench():
    frame_assembly = frame_assembly_body()
    part_a_body = worktop(frame_assembly, "part_a_body", x=190.5, y=-133.23, z=127, rx=-90, ry=-14.74, rz=90)
    part_d_body = shelf(frame_assembly, "part_d_body", x=-165.1, y=120.77, z=127, rx=90, ry=21.98, rz=90)
    return s3d.assembly("adjustable_workbench", frame_assembly, part_a_body, part_d_body)


def worktop(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_a_body = s3d.at(
        part_a_body_fn(
            f"{name}",
        ),
        on=frame,
    )
    s3d.joint(f"{name}_spin", part_a_body, frame, kind="continuous")
    return part_a_body


def shelf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_d_body = s3d.at(part_d_body_fn(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", part_d_body, frame, kind="continuous")
    return part_d_body


def frame_assembly_body():
    support_post_1 = s3d.transform(support_post("support_post_1_piece"), x=-25.4, y=-57.03, z=76.2, ry=90)
    support_post_2 = s3d.transform(support_post("support_post_2_piece"), x=-25.4, y=120.77, z=76.2, ry=90)
    support_post_3 = s3d.transform(support_post("support_post_3_piece"), x=-25.4, y=-57.03, z=25.4, ry=90)
    part_c_piece = part_c("part_c_piece")
    part_c_piece = s3d.transform(part_c_piece, x=0, y=6.47, z=114.3)
    support_post_4 = s3d.transform(support_post("support_post_4_piece"), x=-25.4, y=120.77, z=25.4, ry=90)
    support_post_5 = s3d.transform(support_post("support_post_5_piece"), x=25.4, y=69.97, z=76.2, ry=90)
    support_post_6 = s3d.transform(support_post("support_post_6_piece"), x=25.4, y=-107.83, z=25.4, ry=90)
    support_post_7 = s3d.transform(support_post("support_post_7_piece"), x=25.4, y=69.97, z=25.4, ry=90)
    support_post_8 = s3d.transform(support_post("support_post_8_piece"), x=25.4, y=-107.83, z=76.2, ry=90)
    return s3d.group(
        "frame_assembly",
        support_post_1,
        support_post_2,
        support_post_3,
        part_c_piece,
        support_post_4,
        support_post_5,
        support_post_6,
        support_post_7,
        support_post_8,
    )


def part_a_body_fn(name):
    part_a_piece = s3d.transform(part_a(f"{name}_piece"), x=139.7, y=-25.4, z=190.5, ry=90, rz=-90)
    return s3d.group(name, part_a_piece)


def part_d_body_fn(name):
    part_d_piece = s3d.transform(part_d(f"{name}_piece"), x=-63.5, y=-6.35, z=165.1, ry=90, rz=90)
    return s3d.group(name, part_d_piece)


def part_a(name, w=381, d=279.4, h=50.8):
    t = h / 2
    lip_d = d / 11
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.at(plate, z=-t / 2)
    lip = s3d.at(s3d.extrude("lip", s3d.rect(w, lip_d), t), y=-d / 2 + lip_d / 2)
    s3d.join(plate, lip)
    return plate


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def support_post(name, sx=50.8, sy=50.8, sz=330.2):
    return block(name, sx, sy, sz)


def part_c(name, w=381, d=279.4, t=25.4):
    frame = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    frame = aperture(frame, w - 4 * t, d - 4 * t)
    return rebate(frame, w - 2 * t, d - 3 * t, t / 2, t / 2)


def part_d(name, sx=330.2, sy=127, sz=12.7):
    return block(name, sx, sy, sz)


def aperture(ob, w, d):
    return s3d.pocket(ob, s3d.rect(w, d), on=ob.face("top"))


def rebate(ob, w, d, shift, depth):
    return s3d.pocket(ob, s3d.rect(w, d), depth=depth, on=ob.face("top").move(y=shift))
