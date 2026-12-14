import math
import sand3d as s3d


def gas_spring():
    rod_unit = rod_unit_body()
    barrel = sliding_spinning_barrel(rod_unit, "barrel", x=0.02, y=-0.02, z=188.85)
    return s3d.assembly("gas_spring", rod_unit, barrel, rod_unit=rod_unit, barrel=barrel)


def sliding_spinning_barrel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    barrel = s3d.at(barrel_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", barrel, frame, kind="prismatic", range=(0, 65.4))
    s3d.joint(f"{name}_spin", barrel, frame, kind="continuous")
    return barrel


def rod_unit_body():
    piston_rod_piece = s3d.transform(piston_rod("rod_unit_piston_rod"), x=0.02, y=-0.02, z=188.85)
    rod_eye_piece = s3d.transform(rod_eye("rod_unit_rod_eye"), x=0.02, y=-0.02, z=299.9, rx=90, ry=0, rz=0)
    return s3d.group("rod_unit", piston_rod_piece, rod_eye_piece)


def barrel_body(name):
    barrel_piece = s3d.transform(cylinder(f"{name}_piece"), x=0, y=0, z=-61.81, rx=0, ry=0, rz=0)
    return s3d.group(name, barrel_piece)


def piston_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(25.41), 183.15, both=True))


def rod_eye(
    name,
    width=12.6,
    length=38.96,
    height=29.54,
    shaft_d=25.11,
    bore_d=12.58,
    eye_y=4.04,
    crown_d=1.18,
    shank_l=14.95,
):
    radius = height / 2
    angle = math.degrees(math.asin(width / 2 / radius))
    rim = crown_d / 2 + math.sqrt(radius**2 - (width / 2) ** 2)
    profile = s3d.poly(
        [
            (0, -width / 2),
            (rim, -width / 2),
            s3d.arc(center=(crown_d / 2, 0), r=radius, start=-angle, end=angle),
            (0, width / 2),
        ]
    )
    eye = s3d.at(s3d.revolve(name, profile), ry=90, y=eye_y)
    shank = s3d.at(
        s3d.extrude("shank", s3d.circle(shaft_d), shank_l, both=True),
        rx=90,
        y=-length / 2 + shank_l / 2,
    )
    clip = s3d.extrude("clip", s3d.rect(width, length * 2), height * 2, both=True)
    shank = s3d.intersect(shank, clip)
    eye = s3d.join(eye, shank)
    return eye_bore(eye, bore_d, eye_y)


def eye_bore(ob, diameter, offset):
    return s3d.hole(ob, diameter, on=s3d.Frame((0, offset, 0), normal=(1, 0, 0)))


def cylinder(name, d=54.47, bore_d=27.18, length=254, bore_length=177.8):
    body = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(body, bore_d, depth=bore_length, on=s3d.local(body, z=length / 2))
    return body
