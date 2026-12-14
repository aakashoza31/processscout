import sand3d as s3d
import math


def slotted_linkage():
    lever_base = lever_base_body()
    upper_link = link(lever_base, "upper_link", x=-89.7, y=25.34, z=2.49, rz=-12.19)
    lower_link = spinning_link(lever_base, "lower_link", x=69.64, y=-19.47, z=2.49)
    return s3d.assembly("slotted_linkage", lever_base, upper_link, lower_link)


def link(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    upper_link = s3d.at(upper_link_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", upper_link, frame, kind="continuous")
    return upper_link


def spinning_link(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    lower_link = s3d.at(lower_link_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", lower_link, frame, kind="continuous")
    return lower_link


def lever_base_body():
    piece = slotted_lever("lever_base_piece")
    piece = s3d.transform(piece, x=0.42, y=0.68, z=1.22, rz=-12.19)
    return s3d.group("lever_base", piece)


def upper_link_body(name):
    piece = short_coupler(f"{name}_piece")
    piece = s3d.transform(piece, x=33.22, y=-18.92, z=1.27, rz=-24.89)
    return s3d.group(name, piece)


def lower_link_body(name):
    piece = long_coupler(f"{name}_piece")
    piece = s3d.transform(piece, x=-50.8, y=0, z=1.27)
    return s3d.group(name, piece)


def short_coupler(name, length=88.9, width=19.05, thickness=2.54, hole_d=6.35, hole_x=38.1, hole_y=3.17):
    half_l = length / 2
    half_w = width / 2
    clip_x = half_l - width * 0.68
    clip_y = half_w * 0.50
    plate = s3d.extrude(
        name,
        s3d.poly(
            [
                (-half_l, half_w),
                (-half_l, -clip_y),
                (-clip_x, -half_w),
                (half_l, -half_w),
                (half_l, half_w),
            ]
        ),
        thickness,
        both=True,
    )
    s3d.hole(plate, hole_d, on=[(-hole_x, hole_y), (hole_x, hole_y)])
    return plate


def long_coupler(name, length=111.76, width=10.16, thickness=2.54, hole_d=6.35, spacing=101.6):
    plate = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    s3d.hole(plate, hole_d, on=s3d.grid(2, 1, spacing, 0))
    return plate


def slotted_lever(
    name,
    length=203.2,
    width=25.4,
    thickness=2.54,
    bore=6.35,
    end_x=71.91,
    outer_x=93.29,
    offset_y=5.08,
):
    plate = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    dx = outer_x - end_x
    dy = 2 * offset_y
    slot_length = math.sqrt(dx * dx + dy * dy) + bore
    angle = math.degrees(math.atan2(dy, dx))
    profile = s3d.slot(slot_length, bore)
    tool = s3d.extrude("slot_tool", profile, thickness * 2, both=True)
    first = s3d.at(s3d.copy(tool), x=(end_x + outer_x) / 2, y=0, rz=angle)
    second = s3d.at(s3d.copy(tool), x=-(end_x + outer_x) / 2, y=0, rz=-angle)
    s3d.cut(plate, first, second)
    return plate
