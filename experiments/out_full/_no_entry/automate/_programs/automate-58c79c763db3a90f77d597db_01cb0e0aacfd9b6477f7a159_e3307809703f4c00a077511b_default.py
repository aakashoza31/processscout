import math
import sand3d as s3d


def gear_reducer():
    part_a = part_a_body()
    first_screw = fastener(part_a, "first_screw", x=-35.73, y=-10.67, z=52.02, ry=90)
    second_screw = fastener(part_a, "second_screw", x=-35.73, y=19.49, z=21.86, ry=90)
    third_screw = fastener(part_a, "third_screw", x=-35.73, y=19.49, z=52.02, ry=90)
    return s3d.assembly("gear_reducer", part_a, first_screw, second_screw, third_screw)


def fastener(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    screw = s3d.at(
        screw_body(
            f"{name}",
        ),
        on=frame,
    )
    s3d.joint(f"{name}_spin", screw, frame, kind="continuous")
    return screw


def part_a_body():
    ring_gear_piece = s3d.transform(ring_gear("part_a_body_ring_gear"), x=-59.86, y=4.41, z=36.94, rz=90)
    cap_screw_2 = s3d.transform(cap_screw("part_a_body_cap_screw_2"), x=-56.2, y=-10.67, z=21.86, rz=180)
    gearbox_housing_piece = s3d.transform(gearbox_housing("part_a_body_gearbox_housing"), x=-35.03, y=5.26, z=28.5)
    motor_plate_piece = s3d.transform(motor_plate("part_a_body_motor_plate"), x=-76.37, y=4.41, z=36.94, rz=90)
    output_shaft_plate_piece = s3d.transform(
        output_shaft_plate("part_a_body_output_shaft_plate"), x=-20.49, y=4.41, z=43.29, rz=90
    )
    cap_screw_5 = s3d.transform(cap_screw("part_a_body_cap_screw_5"), x=77.37, y=-2.92, z=2.85, rz=90)
    return s3d.group(
        "part_a_body",
        ring_gear_piece,
        cap_screw_2,
        gearbox_housing_piece,
        motor_plate_piece,
        output_shaft_plate_piece,
        cap_screw_5,
    )


def screw_body(name):
    piece = s3d.transform(cap_screw(f"{name}_piece"), z=-20.47, ry=90)
    return s3d.group(name, piece)


def ring_gear(name):
    return s3d.at(s3d.extrude(name, s3d.circle(36.51), 25.4, both=True), rx=90)


def cap_screw(name, shaft_d=3.51, shaft_l=43.72, head_d=5.74, head_l=3.15):
    radius = shaft_d / 2
    head_radius = head_d / 2
    left = -23.98
    shoulder = left + head_l
    shaft_end = 23.5
    profile = [
        (0, left),
        (2.515, left),
        (head_radius, -23.445),
        (head_radius, shoulder),
        (radius, shoulder),
        (radius, shaft_end),
        (1.28, 23.975),
        (0, 23.975),
    ]
    body = s3d.revolve(name, profile)
    body = s3d.at(body, ry=90)
    socket = s3d.at(s3d.cone("socket", 2.77, 1.85, d2=0), ry=90, x=-22.0)
    s3d.cut(body, socket)
    return body


def gearbox_housing(
    name, w=88.45, d=39.39, h=34.92, t=6.85, lug_t=6.35, bore=13.21, gear_center=67.45, inner_d=55.53, outer_d=81.49
):
    bottom = -h / 2
    cy = -0.85
    left = -45.15
    shoulder = 12
    plate = s3d.at(
        s3d.extrude(name, s3d.rect(shoulder - left, d, r=lug_t / 2), t), x=(left + shoulder) / 2, y=cy, z=bottom
    )
    drill_mounts(plate, 5.11, 38.1, 19.05, -22.93, cy)
    s3d.hole(plate, 12.7, depth=3.67, on=s3d.grid(1, 2, 0, 31.75, on=s3d.Frame((shoulder, cy, bottom + t))))
    end = s3d.at(
        s3d.extrude("end", s3d.rect(w - (shoulder - left), d), t + 1.1), x=(shoulder + left + w) / 2, y=cy, z=bottom
    )
    s3d.hole(end, inner_d, on=s3d.Frame((gear_center, cy, 0)))
    rim = s3d.at(s3d.tube("rim", outer_d, inner_d, 10), x=gear_center, y=cy, z=bottom + lug_t)
    limit = sector_limit(shoulder, left + w, d, h, gear_center, cy, bottom)
    rim = s3d.intersect(rim, s3d.copy(limit))
    end = s3d.intersect(end, limit)
    tooth_gaps(rim, gear_center, cy, (inner_d + outer_d) / 4, outer_d - inner_d, 11)
    s3d.join(plate, end, rim)
    lug = make_lug(lug_t, 19.05, h - t, bore)
    s3d.at(lug, x=shoulder - lug_t / 2, y=cy, z=bottom + t)
    return s3d.join(plate, lug)


def sector_limit(start, end, d, h, cx, cy, z):
    slope = math.tan(math.radians(30))
    corner = cx - d / 2 / slope
    tip = (cx - end) * slope
    profile = s3d.poly([(start, -d / 2), (corner, -d / 2), (end, -tip), (end, tip), (corner, d / 2), (start, d / 2)])
    return s3d.at(s3d.extrude("limit", profile, h), y=cy, z=z)


def drill_mounts(ob, d, px, py, x, y):
    return s3d.hole(ob, d, on=s3d.grid(2, 2, px, py, on=s3d.Frame((x, y, 0))))


def make_lug(t, w, h, d):
    r = 5.08
    profile = s3d.poly(
        [
            (-w / 2, -h / 2),
            (w / 2, -h / 2),
            (w / 2, h / 2 - r),
            s3d.arc(center=(w / 2 - r, h / 2 - r), r=r, start=0, end=90),
            (-w / 2 + r, h / 2),
            s3d.arc(center=(-w / 2 + r, h / 2 - r), r=r, start=90, end=180),
        ]
    )
    ob = s3d.extrude("lug", profile, t, both=True)
    s3d.hole(ob, d, on=(0, h / 2 - 9.03))
    ob = s3d.at(ob, rx=90, rz=90)
    return s3d.transform(ob, z=h / 2)


def tooth_gaps(ob, x, y, r, length, n):
    tool = s3d.extrude("gap", s3d.rect(length, 1.8), 4, both=True)
    frames = s3d.ring(n, r, start=150, angle=60, on=s3d.Frame((x, y, -2.5)))
    return s3d.cut(ob, s3d.at(tool, on=frames))


def motor_plate(name, w=38.1, t=7.62, h=38.1):
    plate = s3d.extrude(name, s3d.rect(w, h, chamfer=3.81), t, both=True)
    s3d.hole(plate, 3.8, on=s3d.ring(4, 21.33, start=45))
    s3d.hole(plate, 12.7, on=(0, 0), depth=1.65)
    s3d.hole(plate, 17.46, on=(0, 0), depth=5.97)
    s3d.hole(plate, 2.92, on=[(3.17, -12.3), (-3.17, 12.3)])
    s3d.hole(plate, 4.04, on=[(-9.53, 15.24), (9.53, 15.24)])
    s3d.hole(plate, 4.32, on=[(-2.16, -14.12), (2.16, 14.12)])
    return s3d.at(plate, rx=90)


def output_shaft_plate(
    name,
    w=45.08,
    d=53.34,
    h=50.8,
    t=7.62,
    shaft_d=12.7,
    disk_d=36.51,
    key=3.18,
    small_hole=3.8,
    bore=4.04,
    counter=4.85,
    mount=5.11,
    hole_pitch=30.16,
):
    zc = -shaft_d / 2
    yplate = d / 2 - t
    lower = h / 2 - shaft_d / 2
    outline = [
        (0, h / 2),
        (w / 2, h / 2),
        (w / 2, shaft_d),
        (lower - key, shaft_d),
        (lower, shaft_d - key),
        (lower, -h / 2 + key),
        (lower - key, -h / 2),
        (0, -h / 2),
    ]
    half = s3d.at(s3d.extrude(name, s3d.poly(outline), t, both=True), y=yplate, rx=90)
    plate = s3d.join(half, s3d.transform(s3d.copy(half), mirror="x"))
    front = round_boss(name + "_front", disk_d, t / 2, d / 2 - t / 4, zc)
    rear = round_boss(name + "_rear", disk_d, t / 2, yplate - t * 3 / 4, zc)
    shaft = round_boss(name + "_shaft", shaft_d, d - t * 2, (-d / 2 + yplate - t) / 2, zc)
    s3d.chamfer(shaft, key / 4, edges="top")
    s3d.join(plate, front, rear, shaft)
    mounting_holes(plate, small_hole, hole_pitch, zc - hole_pitch / 2, t, yplate + t / 2)
    mounting_holes(plate, small_hole, hole_pitch, zc + hole_pitch / 2, t, yplate + t / 2)
    mounting_holes(plate, mount, 2 * lower - key, lower, t, yplate + t / 2)
    s3d.hole(plate, counter, depth=shaft_d, on=s3d.grid(2, 1, shaft_d * 1.5).move(y=yplate, z=h / 2))
    s3d.hole(plate, bore, depth=t, on=s3d.grid(2, 1, shaft_d * 1.5).move(y=yplate, z=h / 2 - shaft_d))
    s3d.hole(plate, bore, depth=shaft_d - t / 2 + 1, on=s3d.Frame((0, -d / 2, zc), normal=(0, -1, 0)))
    keyway(plate, key, -d / 2, yplate - t - key, -key / 2)
    return plate


def round_boss(name, diameter, length, y, z):
    return s3d.at(s3d.extrude(name, s3d.circle(diameter), length, both=True), y=y, z=z, rx=90)


def mounting_holes(ob, diameter, pitch, z, depth, y):
    return s3d.hole(ob, diameter, depth=depth, on=s3d.grid(2, 1, pitch, on=s3d.Frame((0, y, z), normal=(0, 1, 0))))


def keyway(ob, width, start, end, bottom):
    path = s3d.poly(
        [
            (-width / 2, start - width),
            (width / 2, start - width),
            (width / 2, end),
            s3d.arc(center=(0, end), r=width / 2, start=0, end=180),
            (-width / 2, start - width),
        ]
    )
    return s3d.cut(ob, s3d.at(s3d.extrude("keyway", path, width), z=bottom))
