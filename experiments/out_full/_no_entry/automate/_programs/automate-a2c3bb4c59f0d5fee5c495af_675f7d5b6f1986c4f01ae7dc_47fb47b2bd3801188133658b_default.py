import math
import sand3d as s3d


def crank_operated_box():
    part_c = part_c_body()
    crank_linkage = linkage(part_c, "crank_linkage", x=-87.35, y=0.08, z=53.05, ry=-90)
    sliding_paddle = paddle(part_c, "sliding_paddle", x=-34, y=-0.06, z=97.02)
    return s3d.assembly("crank_operated_box", part_c, crank_linkage, sliding_paddle)


def linkage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(crank_linkage_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return s3d.assembly(name, body, drive_wheel=body)


def paddle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(sliding_paddle_body(name), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=(-65.3, 0))
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return s3d.assembly(name, body, cam_wheel=body)


def part_c_body():
    top_bottom_panel_1 = s3d.transform(top_bottom_panel("top_bottom_panel_1"), x=-34, y=-0.06, z=104.46)
    drive_wheel_1 = s3d.transform(drive_wheel("drive_wheel_1"), x=17.68, y=0.01, z=52.96, rz=90)
    top_bottom_panel_2 = s3d.transform(top_bottom_panel("top_bottom_panel_2"), x=-34.09, y=-0.12, z=1.55)
    side_panel_1 = s3d.transform(side_panel("side_panel_1"), x=-82.59, y=0.07, z=53.05)
    shaft_cap = s3d.transform(tube("shaft_cap", 25, 3.18, 4.05), x=-34, y=-0.06, z=107.64)
    side_panel_2 = s3d.transform(side_panel("side_panel_2"), x=14.5, y=0.01, z=52.96)
    return s3d.group(
        "part_c_body", top_bottom_panel_1, drive_wheel_1, top_bottom_panel_2, side_panel_1, shaft_cap, side_panel_2
    )


def crank_linkage_body(name):
    piece_drive = s3d.transform(drive_wheel(f"{name}_drive_wheel"), z=-1.59, rx=90)
    piece_shaft = s3d.transform(cross_shaft(f"{name}_cross_shaft"), z=-63.5, ry=90)
    piece_plate_1 = s3d.transform(link_plate(f"{name}_link_plate_1"), x=11.25, z=-125.41, ry=90)
    piece_pin = s3d.transform(pivot_pin(f"{name}_pivot_pin"), x=26, z=-142.87)
    piece_disc = s3d.transform(tube(f"{name}_eccentric_disc", 50, 3.18, 3.85), x=-12, z=-41.59, rz=90)
    piece_plate_2 = s3d.transform(link_plate(f"{name}_link_plate_2"), x=11.25, z=-112.71, ry=90)
    return s3d.group(name, piece_drive, piece_shaft, piece_plate_1, piece_pin, piece_disc, piece_plate_2)


def sliding_paddle_body(name):
    piece_wheel = s3d.transform(cam_wheel(f"{name}_cam_wheel"), z=-30.16, ry=90)
    piece_pin = s3d.transform(pivot_pin(f"{name}_pivot_pin"))
    piece_cam = s3d.transform(paddle_cam(f"{name}_paddle_cam"), x=-0.39, z=53.03)
    return s3d.group(name, piece_wheel, piece_pin, piece_cam)


def top_bottom_panel(name, width=100, depth=70, thickness=3.18, bore_d=4.15):
    panel = s3d.extrude(name, s3d.rect(width, depth), thickness, both=True)
    s3d.hole(panel, bore_d)
    return panel


def drive_wheel(name):
    ob = s3d.extrude(name, s3d.circle(25.0), 3.18, both=True)
    s3d.hole(ob, 3.85)
    return s3d.at(ob, rx=90)


def side_panel(name, t=3.18, w=69.99, h=106, hole_d=4.05):
    body = s3d.extrude(name, s3d.rect(t, w), h - 6, both=True)
    tab_w = w / 7
    tab_h = 3
    profile = s3d.rect(t, tab_w)
    top = s3d.at(s3d.extrude("top_tab", profile, tab_h), on=s3d.grid(1, 3, 0, w / 3.5).move(z=(h - 6) / 2))
    bottom = s3d.at(
        s3d.extrude("bottom_tab", profile, tab_h), on=s3d.grid(1, 3, 0, w / 3.5).move(z=-(h - 6) / 2 - tab_h)
    )
    s3d.join(body, top, bottom)
    s3d.hole(body, hole_d, on=s3d.Frame((0, 0, 0), normal=(1, 0, 0)), depth=t)
    return body


def cross_shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(4.0), 127.0, both=True), ry=90)


def link_plate(name, thickness=3.175, width=20, length=42.5, upper_d=13, hole_d=3.85, pitch=26):
    lower_r = width / 2
    upper_r = upper_d / 2
    lower_z = -length / 2 + lower_r
    upper_z = lower_z + pitch
    tangent_angle = math.degrees(math.asin((lower_r - upper_r) / pitch))
    outline = s3d.poly(
        [
            s3d.arc(center=(0, upper_z), r=upper_r, start=tangent_angle, end=180 - tangent_angle),
            s3d.arc(center=(0, lower_z), r=lower_r, start=180 - tangent_angle, end=360 + tangent_angle),
        ]
    )
    plate = s3d.extrude(name, outline, thickness, both=True)
    plate = bore_pair(plate, hole_d, pitch, (upper_z + lower_z) / 2, thickness)
    return s3d.at(plate, rx=90, rz=90)


def bore_pair(plate, diameter, pitch, middle, thickness):
    frames = s3d.grid(1, 2, 0, pitch, on=s3d.Frame((0, middle, thickness / 2)))
    return s3d.hole(plate, diameter, on=frames)


def pivot_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(4.0), 63.5, both=True))


def cam_wheel(name):
    ob = s3d.extrude(name, s3d.circle(50.0), 3.18, both=True)
    s3d.hole(ob, 3.9)
    return s3d.at(ob, ry=90)


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob)


def paddle_cam(name, w=48.82, t=3.18, h=75.58):
    r = w / 2
    head_z = h - r
    neck_w = w * 0.43
    neck_top = head_z - r * 0.72
    head = s3d.at(s3d.extrude("head", s3d.circle(w), t, both=True), y=head_z)
    neck_profile = s3d.poly(
        [
            (-neck_w / 2, 0),
            (neck_w / 2, 0),
            (neck_w / 2, neck_top),
            (r, head_z - r * 0.42),
            (-r, head_z - r * 0.42),
            (-neck_w / 2, neck_top),
        ]
    )
    neck = s3d.extrude("neck", neck_profile, t, both=True)
    s3d.join(head, neck)
    s3d.transform(head, rx=90, z=-h / 2)
    slot = s3d.at(s3d.box("fork_slot", t, h * 0.20, t * 2), z=-h / 2 + h * 0.10)
    s3d.cut(head, slot)
    return head
