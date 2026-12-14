import math
import sand3d as s3d


def wheelbarrow():
    part_a = part_a_body()
    part_d_body = axle(part_a, "part_d_body", x=-0.04, y=-53.35, z=22.06, rx=90)
    part_b_body = tray(part_d_body, "part_b_body", z=-53.34, rx=-180)
    part_c_body = wheel(part_d_body, "part_c_body", z=-106.68, rx=180)
    return s3d.assembly("wheelbarrow", part_a, part_d_body, part_b_body, part_c_body)


def axle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(part_d_body(f"{name}_body"), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def tray(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(part_b_body(f"{name}_body"), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def wheel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(part_c_body(f"{name}_body"), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def part_a_body():
    piece = s3d.transform(part_a("a"), x=-0.04, y=-53.35, z=25.87)
    return s3d.group("part_a_body", piece)


def part_d_body(name):
    piece = s3d.transform(part_d(f"{name}_piece"), x=0, y=0, z=-53.34, rx=90)
    return s3d.group(name, piece)


def part_b_body(name):
    piece = s3d.transform(part_b(f"{name}_piece"), x=0, y=-6.76, z=0, rx=90)
    return s3d.group(name, piece)


def part_c_body(name):
    piece = s3d.transform(part_c(f"{name}_piece"), x=0, y=-3.81, z=0, rx=90)
    return s3d.group(name, piece)


def part_a(name, w=76.2, d=25.4, h=38.1, bore_d=7.62):
    r = w / 2
    outline = s3d.poly([(-r, 0), s3d.arc(center=(0, 0), r=r, start=0, end=180), (-r, 0)])
    body = s3d.extrude(name, outline, d, both=True)
    body = s3d.transform(body, z=-h / 2, rx=90)
    s3d.hole(body, bore_d, on=s3d.bbox(body, "+Y").move(y=-3.81), depth=d / 2)
    return body


def part_b(
    name,
    width=146.5,
    depth=76.2,
    radius=82.55,
    centre_z=60.55,
    rim_z=28.8,
    rim_r=5.08,
    opening=50.8,
    bore_d=7.62,
    bore_z=-6.76,
):
    body = trough_blank(name, depth, radius, centre_z, rim_z, rim_r)
    cavity = trough_cavity("cavity", opening, width, rim_z, rim_r, depth)
    s3d.cut(body, cavity)
    s3d.hole(body, bore_d, on=s3d.Frame((0, 0, bore_z), normal=(0, 1, 0)))
    return body


def trough_blank(name, depth, radius, centre_z, rim_z, rim_r):
    corner_x = math.sqrt((radius - rim_r) ** 2 - (centre_z - rim_z + rim_r) ** 2)
    corner_z = rim_z - rim_r
    a = math.degrees(math.atan2(corner_z - centre_z, corner_x))
    outline = s3d.poly(
        [
            (-corner_x, rim_z),
            s3d.arc(center=(-corner_x, corner_z), r=rim_r, start=90, end=180 - a),
            s3d.arc(center=(0, centre_z), r=radius, start=180 - a, end=360 + a),
            s3d.arc(center=(corner_x, corner_z), r=rim_r, start=a, end=90),
            (-corner_x, rim_z),
        ]
    )
    ob = s3d.extrude(name, outline, depth, both=True)
    s3d.fillet(ob, rim_r, edges="top bottom")
    return s3d.at(ob, rx=90)


def trough_cavity(name, opening, width, rim_z, rim_r, depth):
    floor = s3d.spline(
        [
            (-width / 2, rim_z + rim_r),
            (-65, rim_z),
            (-50, 18),
            (-40, 9),
            (-30, 3),
            (-15, 0.5),
            (0, 0.5),
            (20, 3),
            (35, 10),
            (50, 21),
            (65, rim_z),
            (width / 2, rim_z + rim_r),
        ]
    )
    profile = s3d.poly([(-width / 2, rim_z + rim_r), floor, (width / 2, rim_z * 2), (-width / 2, rim_z * 2)])
    tool = s3d.at(s3d.extrude(name, profile, depth, both=True), rx=90)
    h = opening / 2
    z = rim_z - rim_r
    mouth = s3d.poly(
        [
            (-h, -rim_z),
            (h, -rim_z),
            (h, z),
            s3d.arc(center=(h + rim_r, z), r=rim_r, start=180, end=90),
            (h + rim_r, rim_z * 2),
            (-h - rim_r, rim_z * 2),
            (-h - rim_r, rim_z),
            s3d.arc(center=(-h - rim_r, z), r=rim_r, start=90, end=0),
        ]
    )
    limit = s3d.at(s3d.extrude("mouth", mouth, width * 2, both=True), rx=90, rz=90)
    return s3d.intersect(tool, limit)


def part_c(name, width=76.2, depth=25.4, height=38.1, bore_d=7.62, bore_depth=12.7):
    radius = width / 2
    base_z = -height / 2
    profile = s3d.poly([(-radius, base_z), (radius, base_z), s3d.arc(center=(0, base_z), r=radius, start=0, end=180)])
    body = s3d.extrude(name, profile, depth, both=True)
    body = s3d.transform(body, rx=90)
    s3d.hole(body, bore_d, on=s3d.Frame((0, -depth / 2, -3.81), normal=(0, -1, 0)), depth=bore_depth)
    return body


def part_d(name):
    return s3d.at(s3d.extrude(name, s3d.circle(7.62), 106.68, both=True), rx=90)
