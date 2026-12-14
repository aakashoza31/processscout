import math

import sand3d as s3d


def rotating_round_cover_alone():
    b0 = rotating_round_cover_body()
    return s3d.assembly("rotating_round_cover_alone", b0)


def rotating_round_cover_body():
    return s3d.group(
        "rotating_round_cover_body",
        s3d.transform(
            rotating_round_cover("rotating_round_cover"), x=0, y=0, z=24.3, rx=0, ry=0, rz=0
        ),
    )


def rotating_round_cover(
    name,
    w=358.9,
    d=388.8,
    h=48.6,
    thickness=20.2,
    rim=26,
    hinge_span=191.09,
    hinge_y=168.01,
    tab_d=8,
    bore=3,
):
    radius = w / 2
    cy = -d / 2 + radius
    flat = hinge_span / 2
    profile = s3d.poly(
        [
            (flat, d / 2),
            (-flat, d / 2),
            s3d.arc(through=(-radius + rim / 2, d / 4), to=(-radius, cy)),
            s3d.arc(center=(0, cy), r=radius, start=180, end=360),
            s3d.arc(through=(radius - rim / 2, d / 4), to=(flat, d / 2)),
        ]
    )
    plate = s3d.extrude(name, profile, rim + 1)
    s3d.fillet(plate, rim, edges="top")
    clip = s3d.at(s3d.box("trim", w * 2, d * 2, thickness), z=rim + 1 - thickness)
    plate = s3d.intersect(plate, clip)
    plate = s3d.at(plate, z=-h / 2 + (h - thickness) / 2 - (rim + 1 - thickness))
    plate = cover_details(plate, hinge_span, hinge_y, h, thickness, tab_d, bore)
    return plate


def cover_details(plate, span, y, h, thickness, tab_d, bore):
    bottom = -thickness / 2
    peg_h = (h - thickness) / 2
    peg = s3d.cylinder("hinge", tab_d * 2, peg_h)
    pegs = s3d.at(peg, on=s3d.grid(2, 1, span), y=y, z=bottom - peg_h)
    s3d.join(plate, pegs)
    tab = s3d.at(s3d.cylinder("tab", tab_d, peg_h), y=-y, z=thickness / 2)
    s3d.join(plate, tab)
    s3d.hole(plate, bore, on=(0, -y))
    return plate
