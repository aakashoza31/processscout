import math

import sand3d as s3d


def curved_bracket_alone():
    b0 = curved_bracket_body()
    return s3d.assembly("curved_bracket_alone", b0)


def curved_bracket_body():
    return s3d.group(
        "curved_bracket_body",
        s3d.transform(curved_bracket("curved_bracket"), x=0, y=0, z=98.19, rx=0, ry=0, rz=0),
    )


def curved_bracket(
    name,
    thickness=2.54,
    inner_radius=171.45,
    slot_inner=180.975,
    slot_outer=187.325,
    outer_radius=196.85,
    width=196.44,
    height=196.38,
    eccentricity=6.35,
    outer_shift=0.31,
    end_margin=12.7,
):
    cy = -width / 2
    cz = height / 2
    oy = cy - outer_shift
    oz = cz - eccentricity
    bottom = -height / 2
    a0 = math.degrees(math.asin((bottom - oz) / outer_radius))
    a1 = math.degrees(math.asin((cz - oz) / outer_radius))
    bottom_y = oy + math.sqrt(outer_radius**2 - (bottom - oz) ** 2)
    top_y = oy + math.sqrt(outer_radius**2 - (cz - oz) ** 2)
    outline = s3d.poly(
        [
            (cy, bottom),
            (bottom_y, bottom),
            s3d.arc(center=(oy, oz), r=outer_radius, start=a0, end=a1),
            (cy + inner_radius, cz),
            s3d.arc(center=(cy, cz), r=inner_radius, start=0, end=-90),
            (cy, bottom),
        ]
    )
    plate = s3d.extrude(name, outline, thickness, both=True)
    plate = curved_slot(
        plate, cy, cz, (slot_inner + slot_outer) / 2, slot_outer - slot_inner, end_margin
    )
    return s3d.at(plate, rx=90, rz=90)


def curved_slot(plate, cy, cz, r, width, margin):
    angle = math.degrees(math.asin(margin / r))
    path = s3d.arc(center=(cy, cz), r=r, start=-90 + angle, end=-angle)
    return s3d.pocket(plate, s3d.stroke(path, width))
