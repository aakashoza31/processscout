import math

import sand3d as s3d


def damper_plate_alone():
    b0 = damper_plate_body()
    return s3d.assembly("damper_plate_alone", b0)


def damper_plate_body():
    return s3d.group(
        "damper_plate_body",
        s3d.transform(damper_plate("damper_plate"), x=0, y=0, z=12.11, rx=0, ry=0, rz=0),
    )


def damper_plate(name, w=40.92, d=7.112, h=24, lip_d=1.27, lean=10, arc_angle=135, land=1.27):
    radius = lip_d / 2
    slope = math.tan(math.radians(lean))
    centre_x = (w / 2 - h / 2 * slope - radius / math.cos(math.radians(lean))) * math.cos(
        math.radians(lean)
    )
    half = sloped_half(name, centre_x, d, h, radius, lean, arc_angle, land)
    other = s3d.transform(s3d.copy(half), mirror="x")
    plate = s3d.join(half, other)
    trim = s3d.extrude("end_planes", s3d.rect(w * 2, d * 2), h, both=True)
    return s3d.intersect(plate, trim)


def sloped_half(name, cx, d, h, r, lean, arc_angle, land):
    cy = d / 2 - r
    start = 90 - arc_angle
    tip_x = cx + r * math.cos(math.radians(start))
    tip_y = cy + r * math.sin(math.radians(start))
    knee_y = -d / 2 + land
    knee_x = tip_x - (tip_y - knee_y) / math.tan(math.radians(180 - arc_angle))
    profile = s3d.poly(
        [
            (-d, -d / 2),
            (knee_x, -d / 2),
            (knee_x, knee_y),
            (tip_x, tip_y),
            s3d.arc(center=(cx, cy), r=r, start=start, end=90),
            (-d, d / 2),
        ]
    )
    solid = s3d.extrude(name, profile, h * 2, both=True)
    return s3d.at(solid, ry=lean)
