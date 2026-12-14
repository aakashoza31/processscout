import math
import sand3d as s3d


def hand_spinner():
    bearing_support = bearing_support_body()
    spinner_carrier = spinner(bearing_support, "spinner_carrier", x=0.9, y=0.6, z=3, rz=142.77)
    return s3d.assembly("hand_spinner", bearing_support, spinner_carrier)


def spinner(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    spinner_carrier = s3d.at(spinner_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", spinner_carrier, frame, kind="continuous")
    return spinner_carrier


def bearing_support_body():
    top_cap_piece = top_cap("bearing_support_top_cap")
    top_cap_piece = s3d.transform(top_cap_piece, x=0.9, y=0.6, z=8.5)
    bearing_piece = bearing("bearing_support_bearing")
    bearing_piece = s3d.transform(bearing_piece, x=0.9, y=0.6, z=7)
    bottom_cap_piece = bottom_cap("bearing_support_bottom_cap")
    bottom_cap_piece = s3d.transform(bottom_cap_piece, x=0.9, y=0.6, z=1.5)
    return s3d.group("bearing_support", top_cap_piece, bearing_piece, bottom_cap_piece)


def spinner_carrier_body(name):
    spinner_carrier_piece = spinner_rotor(f"{name}_piece")
    spinner_carrier_piece = s3d.transform(spinner_carrier_piece, x=0.36, y=1.04, z=4)
    return s3d.group(name, spinner_carrier_piece)


def top_cap(name, width=18, height=11, bore_d=4.5, stem_d=8, flange_d=18):
    stem = s3d.at(s3d.cylinder("stem", stem_d, 8), z=-height / 2)
    flange = s3d.at(s3d.cylinder("flange", flange_d, 1), z=height / 2 - 3)
    taper = s3d.at(s3d.cone("taper", flange_d, 2, d2=14), z=height / 2 - 2)
    cap = s3d.join(stem, flange, taper)
    s3d.hole(cap, bore_d)
    return cap


def bearing(name):
    ob = s3d.extrude(name, s3d.circle(22.0), 8.0, both=True)
    s3d.hole(ob, 8.0)
    return s3d.at(ob)


def bottom_cap(name, outer_d=18, thickness=3, bore_d=5):
    radius = outer_d / 2
    inner = bore_d / 2
    bevel_height = (outer_d - 14) / 2
    profile = [
        (inner, -thickness / 2),
        (radius - bevel_height, -thickness / 2),
        (radius, -thickness / 2 + bevel_height),
        (radius, thickness / 2),
        (inner, thickness / 2),
    ]
    return s3d.revolve(name, profile)


def spinner_rotor(
    name,
    diameter=80,
    thickness=8,
    bore=22,
    pitch=25.46,
    relief=26.27,
    relief_radius=27.59,
    corner=9.56,
    corner_radius=37.7,
    flat=13.12,
    cx=-0.36,
    cy=-1.04,
):
    plate = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    plate = rotor_reliefs(plate, diameter, thickness, relief, relief_radius, corner, corner_radius, flat)
    s3d.hole(plate, bore)
    s3d.hole(plate, bore, on=s3d.ring(3, pitch, start=90))
    return s3d.at(plate, x=cx, y=cy)


def rotor_reliefs(plate, diameter, thickness, relief, relief_radius, corner, corner_radius, flat):
    r, f, outer = relief / 2, corner / 2, diameter / 2
    phase = 30
    delta = math.degrees(
        math.acos((corner_radius**2 + relief_radius**2 - (r + f) ** 2) / (2 * corner_radius * relief_radius))
    )
    angle = phase - delta
    x = relief_radius * math.cos(math.radians(phase))
    y = relief_radius * math.sin(math.radians(phase))
    fx = corner_radius * math.cos(math.radians(angle))
    fy = corner_radius * math.sin(math.radians(angle))
    tangent = math.degrees(math.atan2(fy - y, fx - x))
    outer_delta = math.degrees(math.acos((outer**2 + corner_radius**2 - f**2) / (2 * outer * corner_radius)))
    end = angle + outer_delta
    ex, ey = outer * math.cos(math.radians(end)), outer * math.sin(math.radians(end))
    fend = math.degrees(math.atan2(ey - fy, ex - fx))
    start_y = y - math.sqrt(r * r - (flat - x) ** 2)
    start = math.degrees(math.atan2(start_y - y, flat - x))
    outline = s3d.poly(
        [
            (flat, start_y),
            s3d.arc(center=(x, y), r=r, start=start, end=tangent),
            s3d.arc(center=(fx, fy), r=f, start=tangent + 180, end=fend),
            (diameter, ey),
            (diameter, diameter),
            (flat, diameter),
        ]
    )
    tool = s3d.extrude("scallop", outline, thickness, both=True)
    return s3d.cut(plate, s3d.at(tool, on=s3d.ring(3, 0)))
