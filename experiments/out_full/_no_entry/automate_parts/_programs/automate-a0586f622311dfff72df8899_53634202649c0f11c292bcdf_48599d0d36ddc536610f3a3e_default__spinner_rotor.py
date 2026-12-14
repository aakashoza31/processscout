import math

import sand3d as s3d


def spinner_rotor_alone():
    b0 = spinner_rotor_body()
    return s3d.assembly("spinner_rotor_alone", b0)


def spinner_rotor_body():
    return s3d.group(
        "spinner_rotor_body",
        s3d.transform(spinner_rotor("spinner_rotor"), x=0, y=0, z=4, rx=0, ry=0, rz=0),
    )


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
    plate = rotor_reliefs(
        plate, diameter, thickness, relief, relief_radius, corner, corner_radius, flat
    )
    s3d.hole(plate, bore)
    s3d.hole(plate, bore, on=s3d.ring(3, pitch, start=90))
    return s3d.at(plate, x=cx, y=cy)


def rotor_reliefs(plate, diameter, thickness, relief, relief_radius, corner, corner_radius, flat):
    r, f, outer = relief / 2, corner / 2, diameter / 2
    phase = 30
    delta = math.degrees(
        math.acos(
            (corner_radius**2 + relief_radius**2 - (r + f) ** 2)
            / (2 * corner_radius * relief_radius)
        )
    )
    angle = phase - delta
    x = relief_radius * math.cos(math.radians(phase))
    y = relief_radius * math.sin(math.radians(phase))
    fx = corner_radius * math.cos(math.radians(angle))
    fy = corner_radius * math.sin(math.radians(angle))
    tangent = math.degrees(math.atan2(fy - y, fx - x))
    outer_delta = math.degrees(
        math.acos((outer**2 + corner_radius**2 - f**2) / (2 * outer * corner_radius))
    )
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
