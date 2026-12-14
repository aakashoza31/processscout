import sand3d as s3d
import math


def hand_crank_mechanism():
    part_a = part_a_body()
    link_carriage = carriage(part_a, "link_carriage", x=15.41, y=-12.54, z=138.81, rx=-90, ry=43.53)
    pivot_axle = axle(part_a, "pivot_axle", x=15.41, y=-12.54, z=138.81, rx=-90, ry=2.64)
    return s3d.assembly("hand_crank_mechanism", part_a, link_carriage, pivot_axle)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(link_carriage_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def axle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(pivot_axle_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def part_a_body():
    support = s3d.transform(support_post("a_support_post"), x=15.41, y=-12.54, z=81.9)
    sector = s3d.transform(crank_sector("a_crank_sector"), x=10.82, y=24.96, z=143.18, ry=43.53)
    pin = s3d.transform(rod("a_link_pin", 6, 50), x=-14.18, y=12.46, z=160.93)
    return s3d.group("part_a_body", support, sector, pin)


def link_carriage_body(name):
    piece = s3d.transform(connecting_link(f"{name}_piece"), x=-13.04, y=23, z=-12.5, rx=90)
    return s3d.group(name, piece)


def pivot_axle_body(name):
    piece = s3d.transform(rod(f"{name}_piece", 13, 50), z=25, rx=90)
    return s3d.group(name, piece)


def support_post(name, width=44.87, depth=50, height=163.83, bore_d=13, shaft_d=23):
    post = s3d.extrude(name, s3d.rect(width, depth / 2), height, both=True)
    post = s3d.at(post, y=depth / 4)
    s3d.hole(post, bore_d, depth=depth / 2, on=s3d.local(post, 0, depth / 4, 56.91, 90, 0, 0))
    shaft = s3d.extrude("shaft", s3d.circle(shaft_d), depth / 2, both=True)
    shaft = s3d.at(shaft, y=-depth / 4, z=56.91, rx=90)
    s3d.join(post, shaft)
    return post


def connecting_link(name, thickness=25, large_d=32.09, shoulder_d=51.06, end_d=11.71, blend_d=10, bore_d=23, pin_d=6):
    crown = (13.04, 23)
    shoulder = (-3.56, 24.35)
    end = (9.16, -33.19)
    left = (-0.73, -28.7)
    right = (17.22, -25.91)
    outline = s3d.poly(
        [
            circle_point(shoulder, shoulder_d / 2, 180),
            s3d.arc(center=shoulder, r=shoulder_d / 2, start=180, end=218),
            circle_point(left, blend_d / 2, 38),
            s3d.arc(center=left, r=blend_d / 2, start=38, end=-24.4),
            s3d.arc(center=end, r=end_d / 2, start=155.6, end=402.1),
            s3d.arc(center=right, r=blend_d / 2, start=222.1, end=160),
            circle_point(crown, large_d / 2, -20),
            s3d.arc(center=crown, r=large_d / 2, start=-20, end=110),
        ]
    )
    plate = s3d.extrude(name, outline, thickness, both=True)
    plate = s3d.hole(plate, bore_d, on=crown)
    plate = s3d.hole(plate, pin_d, on=end)
    plate = s3d.hole(plate, pin_d, on=(-23.64, 18.65))
    return s3d.transform(plate, rx=90)


def circle_point(center, radius, angle):
    a = math.radians(angle)
    return (center[0] + radius * math.cos(a), center[1] + radius * math.sin(a))


def crank_sector(name, outer=60, inner=36.83, thickness=25, width=72.68, bore=13, pin=6, arm_height=8.7):
    radius = outer / 2
    center_x = width / 2 - radius
    left = -width / 2
    end_angle = 180 + math.degrees(math.asin(arm_height / radius))
    arc_end_x = center_x - math.sqrt(radius * radius - arm_height * arm_height)
    outline = s3d.poly(
        [
            (center_x, radius),
            s3d.arc(center=(center_x, 0), r=radius, start=90, end=end_angle - 360),
            (left, -arm_height),
            (left, 0),
            (center_x - inner / 2, 0),
            s3d.arc(center=(center_x, 0), r=inner / 2, start=180, end=90),
            (center_x, radius),
        ]
    )
    sector = s3d.extrude(name, outline, thickness, both=True)
    sector = sector_bores(sector, center_x, left + pin, arm_height, bore, pin)
    return s3d.transform(sector, rx=90)


def sector_bores(ob, center_x, pin_x, arm_height, bore, pin):
    ob = s3d.hole(ob, bore, on=(center_x, 0))
    return s3d.hole(ob, pin, on=(pin_x, -arm_height / 2))


def rod(name, d, length):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True), rx=90)
