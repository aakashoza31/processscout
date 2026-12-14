import math
import sand3d as s3d


def toy_car():
    chassis = chassis_body()
    wheel_carriage = carriage(chassis, "wheel_carriage", x=49.08, y=-21.78, z=8.64, rx=90)
    return s3d.assembly("toy_car", chassis, wheel_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    wheel_carriage = s3d.at(wheel_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", wheel_carriage, frame, kind="prismatic", range=(-46.4, 0))
    return wheel_carriage


def chassis_body():
    part_a_piece = part_a("chassis_piece")
    part_a_piece = s3d.transform(part_a_piece, x=0.03, y=0.22, z=21.9, rx=0, ry=0, rz=0)
    return s3d.group("chassis", part_a_piece)


def wheel_carriage_body(name):
    piece = wheel(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=0, z=1.43, rx=90, ry=0, rz=0)
    return s3d.group(name, piece)


def part_a(
    name,
    w=127.92,
    d=50.02,
    h=34.13,
    roof_left=-24.76,
    roof_right=18.82,
    sill=-13.26,
    wheel_pitch=97.6,
    wheel_d=18,
    recess=5,
    corner=3,
):
    bottom = -h / 2
    outline = s3d.poly(
        [
            (-w / 2, bottom - corner),
            (w / 2, bottom - corner),
            (w / 2, -5.19 + corner),
            (32.27, 1.14),
            (roof_right + corner, h / 2),
            (roof_left - corner, h / 2),
            (-39.21, 0.74),
            (-w / 2, -6.75 + corner),
        ],
        fillet=corner,
    )
    body = s3d.at(s3d.extrude(name, outline, d, both=True), rx=90)
    cross = s3d.poly(
        [
            (-d / 2, bottom - h),
            (d / 2, bottom - h),
            (d / 2, 1.74),
            (d / 2 - recess, h / 2),
            (-d / 2 + recess, h / 2),
            (-d / 2, 1.74),
        ],
        fillet=recess,
    )
    limit = s3d.at(s3d.extrude("roof slopes", cross, w * 2, both=True), rx=90, rz=90)
    s3d.intersect(body, limit)
    base_limit = s3d.extrude("base plane", s3d.rect(w * 2, d * 2), h, both=True)
    s3d.intersect(body, base_limit)
    wheel_recesses(body, d, sill, wheel_pitch, wheel_d, recess)
    return body


def wheel_recesses(body, width, height, pitch, diameter, depth):
    front = s3d.Frame((-0.95, -width / 2, height), normal=(0, -1, 0))
    back = s3d.Frame((-0.95, width / 2, height), normal=(0, 1, 0))
    s3d.hole(body, diameter, on=s3d.grid(2, 1, pitch, on=front), depth=depth)
    s3d.hole(body, diameter, on=s3d.grid(2, 1, pitch, on=back), depth=depth)


def wheel(name, ring_d=12, rim_r=2, web_t=2.86, bore_d=3):
    half = web_t / 2
    radius = ring_d / 2
    angle = math.degrees(math.asin(half / rim_r))
    inner = radius - math.sqrt(rim_r**2 - half**2)
    profile = s3d.poly(
        [
            (0, -half),
            (inner, -half),
            s3d.arc(center=(radius, 0), r=rim_r, start=180 + angle, end=360 + 180 - angle),
            (0, half),
        ]
    )
    ob = s3d.revolve(name, profile)
    ob = axle_bore(ob, bore_d)
    return s3d.at(ob, rx=90)


def axle_bore(ob, diameter):
    return s3d.hole(ob, diameter)
