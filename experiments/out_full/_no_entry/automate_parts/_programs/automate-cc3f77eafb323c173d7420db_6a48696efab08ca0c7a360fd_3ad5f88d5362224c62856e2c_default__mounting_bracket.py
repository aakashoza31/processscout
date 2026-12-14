import math

import sand3d as s3d


def mounting_bracket_alone():
    b0 = mounting_bracket_body()
    return s3d.assembly("mounting_bracket_alone", b0)


def mounting_bracket_body():
    return s3d.group(
        "mounting_bracket_body",
        s3d.transform(mounting_bracket("mounting_bracket"), x=0, y=0, z=7.5, rx=0, ry=0, rz=0),
    )


def mounting_bracket(
    name, w=47.23, d=19.79, h=15, bore_d=5.5, half_angle=10, lip_t=4, base_h=7, bore_y=-2.9
):
    outer_r = w / (2 * math.sin(math.radians(half_angle)))
    cy = outer_r - d / 2
    inner_r = (cy - d / 2) / math.cos(math.radians(half_angle))
    base = curved_band(name, outer_r, inner_r, cy, half_angle, base_h, -h / 2)
    lip = curved_band("lip", inner_r + lip_t, inner_r, cy, half_angle, h - base_h, base_h - h / 2)
    part = s3d.join(base, lip)
    return mounting_bore(part, bore_d, bore_y)


def curved_band(name, outer_r, inner_r, cy, half_angle, height, z):
    outline = s3d.poly(
        [
            s3d.arc(center=(0, cy), r=outer_r, start=270 - half_angle, end=270 + half_angle),
            s3d.arc(center=(0, cy), r=inner_r, start=270 + half_angle, end=270 - half_angle),
        ]
    )
    return s3d.at(s3d.extrude(name, outline, height), z=z)


def mounting_bore(part, diameter, y):
    return s3d.hole(part, diameter, on=(0, y))
