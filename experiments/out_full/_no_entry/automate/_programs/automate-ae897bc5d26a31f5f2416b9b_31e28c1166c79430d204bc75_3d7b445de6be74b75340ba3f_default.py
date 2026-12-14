import math
import sand3d as s3d


def grooved_pulley_mount():
    fixed_bracket = fixed_bracket_body()
    sliding_axle = axle(fixed_bracket, "sliding_axle", x=14.83, y=-7.22, z=18.82, ry=90)
    pulley_carrier = pulley(sliding_axle, "pulley_carrier", z=-9.92, rz=-180)
    return s3d.assembly("grooved_pulley_mount", fixed_bracket, sliding_axle, pulley_carrier)


def axle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(sliding_axle_body(f"{name}_axle_pin"), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=(-9.9, 10.1))
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def pulley(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(pulley_carrier_body(f"{name}_grooved_pulley"), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=(-10.1, 9.9))
    return body


def fixed_bracket_body():
    piece = s3d.at(mounting_bracket("fixed_bracket_mounting_bracket"), x=-0.03, y=11.74, z=9.66)
    return s3d.group("fixed_bracket", piece)


def sliding_axle_body(name):
    piece = s3d.transform(axle_pin(f"{name}_piece"), z=-15)
    return s3d.group(name, piece)


def pulley_carrier_body(name):
    piece = s3d.transform(grooved_pulley(f"{name}_piece"), z=-5, ry=-90, rz=180)
    return s3d.group(name, piece)


def mounting_bracket(
    name,
    w=50,
    d=32.98,
    h=27.38,
    plate_h=20,
    thickness=10,
    ear_d=17.06,
    ear_t=8,
    ear_pitch=22,
    boss_d=5,
    boss_length=1.8,
    bore_d=3,
    mounting_d=4,
    chamfer=1,
):
    front = d / 2
    root = front - thickness
    bottom = -h / 2
    top = bottom + plate_h
    cy = -d / 2 + ear_d / 2
    cz = h / 2 - ear_d / 2
    plate = s3d.at(
        s3d.extrude(name, s3d.rect(w, plate_h, chamfer=chamfer), thickness, both=True),
        rx=90,
        y=front - thickness / 2,
        z=bottom + plate_h / 2,
    )
    mounting_holes(plate, mounting_d, w - thickness, front, bottom + plate_h / 2, thickness)
    ear = bracket_ear(ear_t, ear_d / 2, root, bottom, top, cy, cz, ear_pitch / 2)
    boss = s3d.extrude(
        "boss",
        s3d.circle(boss_d),
        boss_length,
        on=s3d.Frame((ear_pitch / 2 - ear_t / 2 - boss_length, cy, cz), normal=(1, 0, 0)),
    )
    ear = s3d.join(ear, boss)
    s3d.hole(
        ear, bore_d, on=s3d.Frame((ear_pitch / 2 + ear_t / 2, cy, cz), normal=(1, 0, 0)), depth=ear_t + boss_length
    )
    twin = s3d.transform(s3d.copy(ear), mirror="x")
    return s3d.join(plate, ear, twin)


def mounting_holes(ob, diameter, pitch, front, z, thickness):
    frame = s3d.Frame((0, front - thickness, z), normal=(0, -1, 0))
    return s3d.hole(ob, diameter, on=s3d.grid(2, 1, pitch, on=frame), depth=thickness, csk=(diameter * 2, 90))


def bracket_ear(t, r, root, bottom, top, cy, cz, x):
    start = 60
    end = 250
    a = math.radians(start)
    b = math.radians(end)
    profile = s3d.poly(
        [
            (root, top),
            (cy + r * math.cos(a), cz + r * math.sin(a)),
            s3d.arc(center=(cy, cz), r=r, start=start, end=end),
            (root, bottom),
        ]
    )
    return s3d.extrude("ear", profile, t, on=s3d.Frame((x - t / 2, 0, 0), normal=(1, 0, 0)))


def grooved_pulley(name, length=10, outer_d=20, bore_d=3, groove_d=14, cone_pitch=4.5, offset=0.15):
    radius = outer_d / 2
    groove_radius = groove_d / 2
    half_len = length / 2
    valley_half = (length - 2 * cone_pitch) / 2
    rim = 2 * valley_half
    profile = [
        (0, -half_len),
        (radius, -half_len),
        (radius, -half_len + rim),
        (groove_radius, -valley_half),
        (groove_radius, valley_half),
        (radius, half_len - rim),
        (radius, half_len),
        (0, half_len),
    ]
    pulley = s3d.at(s3d.revolve(name, profile), ry=90)
    return axle_bore(pulley, bore_d, offset)


def axle_bore(pulley, diameter, offset):
    return s3d.hole(pulley, diameter, on=s3d.Frame(origin=(0, 0, -offset), normal=(1, 0, 0)))


def axle_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(2.9), 30.0, both=True))
