import math
import sand3d as s3d


def storage_case():
    lid = lid_body()
    tray_carriage = drawer(lid, "tray_carriage", x=0.02, y=-0.03, z=21.85)
    return s3d.assembly("storage_case", lid, tray_carriage, tray_carriage=tray_carriage)


def drawer(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    tray_carriage = s3d.at(tray_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", tray_carriage, frame, kind="prismatic", range=(-21.8, 57))
    return tray_carriage


def lid_body():
    outer_shell_piece = s3d.transform(outer_shell("outer_shell"), x=0.02, y=-0.03, z=27.71, rx=0, ry=0, rz=0)
    support_foot_1 = s3d.transform(support_foot("support_foot_1"), x=246.67, y=68.82, z=7.27, rx=0, ry=0, rz=0)
    pull_handle_1 = s3d.transform(pull_handle("pull_handle_1"), x=288.82, y=-0.03, z=30.23, rx=0, ry=0, rz=180)
    pull_handle_2 = s3d.transform(pull_handle("pull_handle_2"), x=-288.78, y=-0.03, z=30.23, rx=0, ry=0, rz=0)
    support_foot_2 = s3d.transform(support_foot("support_foot_2"), x=-246.63, y=68.82, z=7.27, rx=0, ry=0, rz=0)
    cover_piece = s3d.transform(cover("cover"), x=0.02, y=-0.03, z=63.99, rx=0, ry=0, rz=0)
    support_foot_3 = s3d.transform(support_foot("support_foot_3"), x=246.67, y=-68.88, z=7.27, rx=0, ry=0, rz=0)
    support_foot_4 = s3d.transform(support_foot("support_foot_4"), x=-246.63, y=-68.88, z=7.27, rx=0, ry=0, rz=0)
    return s3d.group(
        "lid_body",
        outer_shell_piece,
        support_foot_1,
        pull_handle_1,
        pull_handle_2,
        support_foot_2,
        cover_piece,
        support_foot_3,
        support_foot_4,
    )


def tray_carriage_body(name):
    piece = s3d.transform(sliding_tray(f"{name}_piece"), x=0, y=0, z=11.61, rx=180, ry=0, rz=0)
    return s3d.group(name, piece)


def outer_shell(name, length=560.78, width=205.18, height=26.39):
    thickness = 1
    wall_h = height - thickness
    bottom = s3d.at(s3d.extrude(name, s3d.rect(length, width), thickness, both=True), z=thickness / 2)
    long_wall = s3d.at(
        s3d.extrude("long_wall", s3d.rect(length, thickness), wall_h, both=True),
        y=width / 2 - thickness / 2,
        z=thickness + wall_h / 2,
    )
    long_pair = s3d.transform(s3d.copy(long_wall), mirror="y")
    end_wall = s3d.at(
        s3d.extrude("end_wall", s3d.rect(thickness, width - 2 * thickness), wall_h, both=True),
        x=length / 2 - thickness / 2,
        z=thickness + wall_h / 2,
    )
    end_pair = s3d.transform(s3d.copy(end_wall), mirror="x")
    s3d.join(bottom, long_wall, long_pair, end_wall, end_pair)
    return s3d.transform(bottom, z=-height / 2)


def support_foot(name, height=14.5, bottom_d=18.09, top_d=25):
    body = s3d.cone(name, bottom_d, height, d2=top_d)
    body = s3d.at(body, z=-height / 2)
    s3d.fillet(body, 0.25, edges="bottom")
    return body


def pull_handle(
    name,
    width=23.72,
    length=114.3,
    height=16.74,
    thickness=1.5,
    tab_length=19.05,
    corner_radius=5.08,
    bend_radius=3,
    opening_edge=3.92,
):
    left = -width / 2
    right = width / 2
    end = length / 2
    shoulder = end - tab_length
    top = height / 2
    bend_x = right - bend_radius
    bend_z = top - bend_radius
    outline = s3d.poly(
        [
            (left, -end + corner_radius),
            s3d.arc(center=(left + corner_radius, -end + corner_radius), r=corner_radius, start=180, end=270),
            (bend_x, -end),
            (bend_x, -shoulder),
            (opening_edge, -shoulder),
            (opening_edge, shoulder),
            (bend_x, shoulder),
            (bend_x, end),
            (left + corner_radius, end),
            s3d.arc(center=(left + corner_radius, end - corner_radius), r=corner_radius, start=90, end=180),
        ]
    )
    plate = s3d.at(s3d.extrude(name, outline, thickness), z=top - thickness)
    tab = bent_tab(right, end, shoulder, top, height, thickness, bend_radius, corner_radius)
    twin = s3d.transform(s3d.copy(tab), mirror="y")
    return s3d.join(plate, tab, twin)


def bent_tab(right, end, shoulder, top, height, thickness, bend_radius, corner_radius):
    cx = right - bend_radius
    cz = top - bend_radius
    inner = bend_radius - thickness
    profile = s3d.poly(
        [
            (cx, cz + bend_radius),
            s3d.arc(center=(cx, cz), r=bend_radius, start=90, end=0),
            (cx + inner, cz),
            s3d.arc(center=(cx, cz), r=inner, start=0, end=90),
        ]
    )
    bend = s3d.at(s3d.extrude("bend", profile, end - shoulder), rx=90, y=end)
    bottom = -height / 2
    shape = s3d.poly(
        [
            (shoulder, cz),
            (shoulder, bottom + corner_radius),
            s3d.arc(center=(shoulder + corner_radius, bottom + corner_radius), r=corner_radius, start=180, end=270),
            (end - corner_radius, bottom),
            s3d.arc(center=(end - corner_radius, bottom + corner_radius), r=corner_radius, start=270, end=360),
            (end, cz),
        ]
    )
    leg = s3d.at(s3d.extrude("tab", shape, thickness), rx=90, rz=90, x=right - thickness)
    return s3d.join(bend, leg)


def sliding_tray(name, w=553.87, d=198.27, h=23.22):
    wall = (w + d) / 2 - (w + d) / 2 + 0.99
    blank = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    tray = s3d.shell(blank, wall, open="top")
    return tray


def cover(name, length=567.69, width=212.09, height=76.2):
    t = 1.99
    roof = s3d.at(s3d.extrude("roof", s3d.rect(length, width), t, both=True), z=height / 2 - t / 2)
    skirt_h = height - t
    xwall = s3d.at(s3d.extrude("long_skirt", s3d.rect(length, t), skirt_h, both=True), z=-t / 2)
    ywall = s3d.at(s3d.extrude("end_skirt", s3d.rect(t, width - 2 * t), skirt_h, both=True), z=-t / 2)
    xwall = s3d.at(xwall, y=width / 2 - t / 2)
    other_x = s3d.transform(s3d.copy(xwall), mirror="y")
    ywall = s3d.at(ywall, x=length / 2 - t / 2)
    other_y = s3d.transform(s3d.copy(ywall), mirror="x")
    return s3d.join(roof, xwall, other_x, ywall, other_y)
