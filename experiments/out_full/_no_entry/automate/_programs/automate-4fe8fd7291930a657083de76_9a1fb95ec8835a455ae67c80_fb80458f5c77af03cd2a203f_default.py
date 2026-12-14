import math
import sand3d as s3d


def triangle_spinner():
    bearing_core = bearing_core_body()
    rotor_plate = rotor(bearing_core, "rotor_plate", x=-0.03, y=10.96, z=12.95, rx=5.08, ry=8.58, rz=1.14)
    upper_button = button(bearing_core, "upper_button", x=-0.03, y=10.96, z=12.95, rx=5.08, ry=8.58, rz=1.14)
    lower_button = button(
        bearing_core, "lower_button", x=-0.23, y=11.08, z=11.59, rx=-174.92, ry=8.58, rz=1.14, range=(-3.1, 0)
    )
    return s3d.assembly("triangle_spinner", bearing_core, rotor_plate, upper_button, lower_button)


def rotor(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotor_plate = s3d.at(rotor_plate_body(name), on=frame)
    s3d.joint(f"{name}_spin", rotor_plate, frame, kind="continuous")
    return rotor_plate


def button(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, range=(-1.7, 0)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    button = s3d.at(button_body(name), on=frame)
    s3d.joint(f"{name}_slide", button, frame, kind="prismatic", range=range)
    s3d.joint(f"{name}_spin", button, frame, kind="continuous")
    return button


def bearing_core_body():
    bearing_piece = bearing("bearing_core_piece")
    bearing_piece = s3d.transform(bearing_piece, x=-0.03, y=10.96, z=12.95, rx=-84.92, ry=8.58, rz=1.14)
    return s3d.group("bearing_core", bearing_piece)


def rotor_plate_body(name):
    rotor_plate_piece = triangular_rotor(f"{name}_piece")
    rotor_plate_piece = s3d.transform(rotor_plate_piece, x=0, y=-11, z=0, rx=180, ry=0, rz=0)
    return s3d.group(name, rotor_plate_piece)


def button_body(name):
    button_piece = spinner_button(f"{name}_piece")
    button_piece = s3d.transform(button_piece, x=0, y=0, z=2, rx=0, ry=0, rz=0)
    return s3d.group(name, button_piece)


def spinner_button(
    name,
    stem_d=8.15,
    stem_len=3.59,
    collar_d=10.25,
    collar_len=1,
    rim_d=16.05,
    rim_r=1.5,
    sphere_d=41.75,
    sphere_z=23.18,
    underside=0.8,
):
    shoulder = underside - collar_len
    stem = s3d.at(s3d.cylinder(name, stem_d, stem_len), z=shoulder - stem_len)
    collar = s3d.at(s3d.cylinder("collar", collar_d, collar_len), z=shoulder)
    head = dish_head("head", rim_d / 2, rim_r, sphere_d / 2, sphere_z, underside)
    return s3d.join(stem, collar, head)


def dish_head(name, radius, rounding, sphere_r, sphere_z, base):
    cz = base + rounding
    tangent = math.degrees(math.atan2(sphere_z - cz, -radius))
    outline = s3d.poly(
        [
            (0, base),
            (radius, base),
            s3d.arc(center=(radius, cz), r=rounding, start=-90, end=tangent),
            s3d.arc(center=(0, sphere_z), r=sphere_r, start=tangent - 180, end=-90),
            (0, base),
        ]
    )
    return s3d.revolve(name, outline)


def triangular_rotor(name, w=76.21, h=66.01, t=7, bore_d=22):
    plate = s3d.extrude(name, s3d.poly([(-w / 2, -h / 2), (w / 2, -h / 2), (0, h / 2)]), t, both=True)
    s3d.hole(plate, bore_d, on=(0, -11))
    score_lines(plate, w, h, t)
    return plate


def score_lines(plate, w, h, t):
    half = w / 4
    lower = -h / 2
    mid = 0
    length = (half * half + (h / 2) * (h / 2)) ** 0.5
    depth = t / 10
    width = t / 12
    horizontal = s3d.at(s3d.extrude("score", s3d.rect(w / 2, width), depth), y=mid, z=t / 2 - depth / 2)
    left = s3d.at(
        s3d.extrude("score", s3d.rect(length, width), depth), x=-half / 2, y=lower / 2, z=t / 2 - depth / 2, rz=-60
    )
    right = s3d.at(
        s3d.extrude("score", s3d.rect(length, width), depth), x=half / 2, y=lower / 2, z=t / 2 - depth / 2, rz=60
    )
    s3d.cut(plate, horizontal, left, right)


def bearing(
    name,
    d=22,
    width=7,
    bore_d=8,
    chamfer=0.33,
    race_d=15,
    race_r=1.69,
    slot_width=1.32,
    recess=1,
    lip_d=10,
    rim_d=20,
    shield_lip=0.29,
    shield_depth=0.27,
):
    r = d / 2
    ri = bore_d / 2
    h = width / 2
    profile = [
        (ri + chamfer, -h),
        (r - chamfer, -h),
        (r, -h + chamfer),
        (r, h - chamfer),
        (r - chamfer, h),
        (ri + chamfer, h),
        (ri, h - chamfer),
        (ri, -h + chamfer),
    ]
    body = s3d.revolve(name, profile)
    body = raceway(body, race_d / 2, race_r, slot_width, width - 2 * recess)
    body = face_recess(body, lip_d / 2, rim_d / 2, h, recess, shield_lip, shield_depth)
    return s3d.at(body, rx=90)


def raceway(ob, radius, radius_cut, slot_width, length):
    groove = s3d.revolve("raceway", s3d.poly([s3d.arc(center=(radius, 0), r=radius_cut, start=0, end=360)]))
    slot = s3d.revolve(
        "race clearance",
        [
            (radius - slot_width / 2, -length / 2),
            (radius + slot_width / 2, -length / 2),
            (radius + slot_width / 2, length / 2),
            (radius - slot_width / 2, length / 2),
        ],
    )
    return s3d.cut(ob, groove, slot)


def face_recess(ob, inner, outer, half_width, depth, lip, inset):
    outline = [
        (inner, half_width),
        (outer, half_width),
        (outer, half_width - depth),
        (outer - lip, half_width - depth),
        (outer - lip, half_width - inset),
        (inner + lip, half_width - inset),
        (inner + lip, half_width - depth),
        (inner, half_width - depth),
    ]
    tool = s3d.revolve("face recess", outline)
    twin = s3d.transform(s3d.copy(tool), mirror="z")
    return s3d.cut(ob, tool, twin)
