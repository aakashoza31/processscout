import math
import sand3d as s3d


def servo_linkage_platform():
    fixed_mount = fixed_mount_body()
    drive_link_carrier = carrier(fixed_mount, "drive_link_carrier", x=42.9, y=-77, z=14.75, rx=-90)
    crank_carrier = crank_linkage(drive_link_carrier, "crank_carrier", x=-69.14, y=-144.29, z=4, rz=-10.01)
    platform_carriage = servo_platform(crank_carrier, "platform_carriage", x=-10.46, y=119.54, z=10, rx=180)
    sliding_rod_carrier = sliding_carrier(
        platform_carriage, "sliding_rod_carrier", x=-58.35, y=107.69, z=-18.5, rx=90, rz=-10.01
    )
    return s3d.assembly(
        "servo_linkage_platform",
        fixed_mount,
        drive_link_carrier,
        crank_carrier,
        platform_carriage,
        sliding_rod_carrier,
        drive_link_carrier=drive_link_carrier,
        crank_carrier=crank_carrier,
        platform_carriage=platform_carriage,
        sliding_rod_carrier=sliding_rod_carrier,
    )


def carrier(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    drive_link_carrier = s3d.at(drive_link_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", drive_link_carrier, frame, kind="continuous")
    return drive_link_carrier


def crank_linkage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    crank_carrier = s3d.at(crank_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", crank_carrier, frame, kind="continuous")
    return crank_carrier


def servo_platform(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    platform_carriage = s3d.at(platform_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", platform_carriage, frame, kind="continuous")
    return platform_carriage


def sliding_carrier(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_rod_carrier = s3d.at(sliding_rod_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_rod_carrier, frame, kind="prismatic", range=(-26, 26))
    return sliding_rod_carrier


def fixed_mount_body():
    pivot_bracket_piece = pivot_bracket("fixed_mount_piece")
    pivot_bracket_piece = s3d.transform(pivot_bracket_piece, x=42.9, y=-79.5, z=12.99)
    return s3d.group("fixed_mount", pivot_bracket_piece)


def drive_link_carrier_body(name):
    drive_link_carrier_piece = drive_link(f"{name}_piece")
    drive_link_carrier_piece = s3d.transform(drive_link_carrier_piece, x=-34.57, y=-72.14, z=2, rx=90, rz=-17.87)
    return s3d.group(name, drive_link_carrier_piece)


def crank_carrier_body(name):
    crank_carrier_connecting_link = connecting_link(f"{name}_connecting_link")
    crank_carrier_connecting_link = s3d.transform(crank_carrier_connecting_link, x=-5.23, y=59.77, z=2, rx=90)
    crank_carrier_servo_crank = servo_crank(f"{name}_servo_crank")
    crank_carrier_servo_crank = s3d.transform(crank_carrier_servo_crank, x=-10.47, y=109.59, z=7, rx=90)
    return s3d.group(name, crank_carrier_connecting_link, crank_carrier_servo_crank)


def platform_carriage_body(name):
    platform_carriage_mounting_plate = mounting_plate(f"{name}_mounting_plate")
    platform_carriage_mounting_plate = s3d.transform(
        platform_carriage_mounting_plate, x=15.21, y=-4.21, z=-71.19, rx=-90, rz=-10.01
    )
    platform_carriage_servo_motor = servo_motor(f"{name}_servo_motor")
    platform_carriage_servo_motor = s3d.transform(
        platform_carriage_servo_motor, x=9.65, y=-1.7, z=-18.5, rx=-90, rz=-10.01
    )
    return s3d.group(name, platform_carriage_mounting_plate, platform_carriage_servo_motor)


def sliding_rod_carrier_body(name):
    sliding_rod_carrier_piece = sliding_rod(f"{name}_piece")
    return s3d.group(name, sliding_rod_carrier_piece)


def mounting_plate(name, w=221.3, d=138, h=33, t=5, end_r=78.06, bore=56, screw=2.9):
    cx, cy = -9.89, -0.19
    ztop = h / 2
    left = -108.39
    rc = 10
    ex = 35.11
    a = math.degrees(math.asin(d / (2 * end_r)))
    xe = ex + math.sqrt(end_r**2 - (d / 2) ** 2)
    profile = s3d.poly(
        [
            (left + rc, cy - d / 2),
            (xe, cy - d / 2),
            s3d.arc(center=(ex, cy), r=end_r, start=-a, end=a),
            (left + rc, cy + d / 2),
            s3d.arc(center=(left + rc, cy + d / 2 - rc), r=rc, start=90, end=180),
            (left, cy - d / 2 + rc),
            s3d.arc(center=(left + rc, cy - d / 2 + rc), r=rc, start=180, end=270),
        ]
    )
    plate = s3d.at(s3d.extrude(name, profile, t), z=ztop - t)
    plate = s3d.hole(plate, bore, on=s3d.Frame((cx, cy, ztop)), csk=(bore + 1.6, 90))
    plate = mounting_bosses(plate, cx - 82, cy, ztop, t, 105, 23, 27)
    plate = s3d.hole(plate, 12, on=[s3d.Frame((12.71, -52.82, ztop)), s3d.Frame((-32.69, 52.34, ztop))])
    plate = s3d.hole(plate, screw, on=s3d.grid(2, 2, 90, 90, on=s3d.Frame((cx, cy, ztop))))
    plate = edge_bracket(plate, -61.39, -59.615, ztop - t, depth=18.15, height=20, screw=screw, side=1)
    plate = edge_bracket(plate, -0.39, -59.615, ztop - t, depth=18.15, height=20, screw=screw, side=-1)
    plate = edge_bracket(plate, -17.39, 59.235, ztop - t, depth=18.15, height=20, screw=screw, side=1)
    plate = edge_bracket(plate, 43.61, 59.235, ztop - t, depth=18.15, height=20, screw=screw, side=-1)
    plate = deep_bracket(plate, -50.89, 33.81, ztop - t, h - t, screw)
    rib = s3d.at(s3d.extrude("rear stiffener", s3d.rect(16, 8), h - t), x=-68.39, y=-16.19, z=ztop - h)
    plate = s3d.join(plate, rib)
    clip = s3d.extrude("clip", s3d.rect(12, 12), 7)
    clips = s3d.at(clip, on=s3d.grid(2, 2, 48, 44, on=s3d.Frame((59.11, cy, ztop - t - 7))))
    plate = s3d.join(plate, clips)
    return plate


def mounting_bosses(plate, x, y, top, t, pitch, d, outer):
    frames = s3d.grid(1, 2, 0, pitch, on=s3d.Frame((x, y, top - t - 7.3)))
    bosses = s3d.at(s3d.cylinder("boss", outer, 7.3), on=frames)
    plate = s3d.join(plate, bosses)
    return s3d.hole(plate, d, on=s3d.grid(1, 2, 0, pitch, on=s3d.Frame((x, y, top))))


def edge_bracket(plate, x, y, z, depth, height, screw, side):
    p = s3d.poly([(-11, 0), (11, 0), (side * 3 + 5, -height), (side * 3 - 5, -height)])
    rib = s3d.at(s3d.extrude("rib", p, depth, both=True), rx=90, x=x, y=y, z=z)
    rib = s3d.hole(
        rib,
        screw,
        on=s3d.grid(1, 2, 0, 10, on=s3d.Frame((x + side * 3, y - depth / 2, z - height / 2), normal=(0, -1, 0))),
    )
    return s3d.join(plate, rib)


def deep_bracket(plate, x, y, z, height, screw):
    bracket = s3d.at(s3d.extrude("deep bracket", s3d.rect(22, 8), height), x=x, y=y, z=z - height)
    bracket = s3d.hole(bracket, screw, on=s3d.grid(2, 1, 10, on=s3d.Frame((x, y, z))))
    return s3d.join(plate, bracket)


def pivot_bracket(name, w=13.1, t=5, h=16.63, shaft_d=13.1, bore_d=3.1, center_z=1.77):
    r = shaft_d / 2
    lower_z = center_z - (h - r)
    outline = s3d.poly(
        [
            (-w / 2, lower_z),
            (w / 2, lower_z),
            (w / 2, center_z),
            s3d.arc(center=(0, center_z), r=r, start=0, end=180),
            (-w / 2, lower_z),
        ]
    )
    plate = s3d.extrude(name, outline, t, both=True, on=s3d.Frame(normal=(0, -1, 0)))
    s3d.hole(plate, bore_d, on=s3d.Frame(origin=(0, 0, center_z), normal=(0, -1, 0)))
    return plate


def sliding_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(23.0), 260.0, both=True))


def connecting_link(name, width=13, span=119.997, thickness=4, hole_d=3):
    angle = 5
    c = math.cos(math.radians(angle))
    q = math.sin(math.radians(angle))
    plate = s3d.extrude(name, s3d.slot(span + width, width), thickness, both=True)
    positions = [
        (-3.18 * q - 36.36 * c, -3.18 * c + 36.36 * q),
        (-5.23 * q - 59.77 * c, -5.23 * c + 59.77 * q),
        (5.23 * q + 59.77 * c, 5.23 * c - 59.77 * q),
    ]
    s3d.hole(plate, hole_d, on=positions)
    return s3d.at(plate, rx=90, ry=-85)


def drive_link(name, width=34.54, thick=4, length=171.54, hole_d=3.1, end_d=13):
    dx = width - end_d
    dz = length - end_d
    pitch = math.hypot(dx, dz)
    plate = s3d.extrude(name, s3d.slot(pitch + end_d, end_d), thick, both=True)
    drill_eyes(plate, hole_d, pitch)
    return s3d.at(plate, rx=90, ry=math.degrees(math.atan2(dz, dx)))


def drill_eyes(plate, diameter, pitch):
    return s3d.hole(plate, diameter, on=s3d.grid(2, 1, pitch))


def servo_crank(name, width=12.98, thick=6, height=32.91):
    upper_x = 2.06
    upper_z = 13.46
    lower_x = 0.01
    lower_z = -9.96
    upper_r = 3
    lower_r = 6.5
    upper = s3d.extrude("upper", s3d.circle(upper_r * 2), thick, both=True)
    upper = s3d.at(upper, rx=90)
    upper = s3d.at(upper, x=upper_x, z=upper_z)
    lower = s3d.extrude("lower", s3d.circle(lower_r * 2), thick, both=True)
    lower = s3d.at(lower, rx=90)
    lower = s3d.at(lower, x=lower_x, z=lower_z)
    web = s3d.extrude("web", s3d.poly([(-0.8, 13.5), (4.9, 13.5), (6.4, -9), (-6.3, -9)]), thick, both=True)
    web = s3d.at(web, rx=90)
    part = s3d.join(lower, upper, web)
    s3d.hole(part, upper_r, on=[s3d.Frame((upper_x, 0, upper_z), normal=(0, 1, 0))])
    s3d.hole(part, upper_r, on=[s3d.Frame((lower_x, 0, lower_z), normal=(0, 1, 0))])
    return part


def servo_motor(
    name,
    w=52.6,
    d=45,
    h=20,
    case_w=40.5,
    case_d=39,
    ear_t=2,
    bore_d=4,
    boss_d=13,
    shaft_d=6,
    shaft_l=4,
    shaft_x=-9.8,
    hole_pitch=48,
    tab_d=5.5,
    tab_h=9,
):
    front = -d / 2 + shaft_l + ear_t
    left = -20.3
    right = left + case_w
    ear_y = -6.5
    body = s3d.at(s3d.extrude(name, s3d.rect(case_w, case_d), h, both=True), x=(left + right) / 2, y=front + case_d / 2)
    ears = s3d.at(s3d.extrude("mounting flange", s3d.rect(w, ear_t), h, both=True), y=ear_y)
    body = s3d.join(body, ears)
    body = mounting_holes(body, bore_d, hole_pitch, ear_y, ear_t, h)
    tab = s3d.at(
        s3d.extrude("cable tab", s3d.rect(left + w / 2, tab_d), tab_h, both=True),
        x=(-w / 2 + left) / 2,
        y=13.65 + tab_d / 2,
    )
    boss = s3d.at(
        s3d.extrude("output boss", s3d.circle(boss_d), ear_t, both=True), x=shaft_x, y=front - ear_t / 2, rx=90
    )
    shaft = s3d.at(
        s3d.extrude("output shaft", s3d.circle(shaft_d), shaft_l, both=True),
        x=shaft_x,
        y=front - ear_t - shaft_l / 2,
        rx=90,
    )
    return s3d.join(body, tab, boss, shaft)


def mounting_holes(body, diameter, pitch, y, thickness, height):
    face = s3d.Frame((0.2, y - thickness / 2, 0), normal=(0, -1, 0))
    return s3d.hole(body, diameter, depth=thickness, on=s3d.grid(2, 2, pitch, height / 2, on=face))
