import math
import sand3d as s3d


def swivel_clevis():
    fixed_yoke = fixed_yoke_body()
    pivoting_yoke = yoke(fixed_yoke, "pivoting_yoke", x=0.6, y=7.43, z=9.04, rx=90, ry=53.62)
    return s3d.assembly("swivel_clevis", fixed_yoke, pivoting_yoke, pivoting_yoke=pivoting_yoke)


def yoke(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pivoting_yoke = s3d.at(pivoting_yoke_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", pivoting_yoke, frame, kind="continuous")
    return pivoting_yoke


def fixed_yoke_body():
    clevis_yoke_1 = s3d.transform(clevis_yoke("clevis_yoke_1"), x=6.1, y=-0.47, z=7.69)
    return s3d.group("fixed_yoke", clevis_yoke_1)


def pivoting_yoke_body(name):
    piece = s3d.transform(clevis_yoke(f"{name}_piece"), x=-6.25, y=-1.35, z=6.95, rx=-90)
    return s3d.group(name, piece)


def clevis_yoke(
    name,
    w=21,
    d=20.3,
    h=15.3,
    radius=3,
    rail=2,
    step=-1,
    web_end=0.5,
    left_inner=6.15,
    left_outer=8.4,
    right_inner=8.15,
    crown=4.09,
    crown_z=4.65,
    shoulder_z=0.56,
    upper_start=-3.6,
    seat_x=-5.5,
    pin_x=6.25,
    feature_z=1.35,
    seat_d=4,
    seat_depth=0.5,
    seat_angle=21.8,
    pin_d=3.5,
    pin_tip=3.1,
    pin_length=1.2,
    slope=50,
):
    outline = cheek_outline(w, h, radius, crown, crown_z, shoulder_z, slope)
    blank = s3d.at(s3d.extrude("outline tool", outline, d, both=True), rx=90)
    plan = s3d.poly(
        [
            (-w / 2, left_inner),
            (web_end, left_inner),
            (web_end, right_inner),
            (w / 2, right_inner),
            (w / 2, d / 2),
            (step, d / 2),
            (step, left_outer),
            (-w / 2, left_outer),
        ]
    )
    half = s3d.extrude(name, plan, h, both=True)
    s3d.intersect(half, blank)
    tapered_seat(half, seat_x, left_outer, feature_z, seat_d, seat_depth, seat_angle)
    pin = s3d.at(s3d.cone("locating pin", pin_d, pin_length, d2=pin_tip), x=pin_x, y=right_inner, z=feature_z, rx=90)
    s3d.join(half, pin)
    other = s3d.transform(s3d.copy(half), mirror="y")
    lower_start = -w / 2 + radius
    lower = cross_rail("lower rail", lower_start, web_end, right_inner, rail, -h / 2 + rail / 2)
    upper = cross_rail("upper rail", upper_start, web_end, right_inner, rail, h / 2 - rail / 2)
    return s3d.join(half, other, lower, upper)


def cross_rail(name, start, end, depth, t, z):
    return s3d.at(s3d.extrude(name, s3d.rect(end - start, 2 * depth), t, both=True), x=(end + start) / 2, z=z)


def tapered_seat(ob, x, y, z, d, depth, angle):
    mouth = d + 2 * depth * math.tan(math.radians(angle))
    return s3d.hole(ob, d, on=s3d.Frame((x, y, z), normal=(0, 1, 0)), depth=depth, csk=(mouth, 2 * angle))


def cheek_outline(w, h, r, c, cz, sz, slope):
    a = 90 - slope
    dx = r * math.cos(math.radians(a))
    dz = r * math.sin(math.radians(a))
    return s3d.poly(
        [
            (-w / 2, -h / 2),
            (w / 2, -h / 2),
            (w / 2, sz),
            s3d.arc(center=(w / 2 - r, sz), r=r, start=0, end=a),
            (c + dx, cz + dz),
            s3d.arc(center=(c, cz), r=r, start=a, end=90),
            (-c, h / 2),
            s3d.arc(center=(-c, cz), r=r, start=90, end=180 - a),
            (-w / 2 + r - dx, sz + dz),
            s3d.arc(center=(-w / 2 + r, sz), r=r, start=180 - a, end=180),
        ]
    )
