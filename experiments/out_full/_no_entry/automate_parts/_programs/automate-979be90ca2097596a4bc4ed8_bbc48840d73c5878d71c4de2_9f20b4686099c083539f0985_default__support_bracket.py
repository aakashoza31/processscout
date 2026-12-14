import math

import sand3d as s3d


def support_bracket_alone():
    b0 = support_bracket_body()
    return s3d.assembly("support_bracket_alone", b0)


def support_bracket_body():
    return s3d.group(
        "support_bracket_body",
        s3d.transform(support_bracket("support_bracket"), x=0, y=0, z=12, rx=0, ry=0, rz=0),
    )


def support_bracket(
    name,
    w=22,
    d=9,
    h=24,
    wall_w=15.2,
    wall_t=2.4,
    lug_t=3,
    lug_d=8,
    bore_d=3.3,
    corner_r=0.5,
    slope=0.2,
):
    plate_t = h / 12
    plate_z = h / 12
    wall_h = h / 3
    plate = s3d.at(s3d.box(name, w, d, plate_t), z=plate_z)
    wall = s3d.at(
        s3d.extrude("wall", s3d.rect(wall_w, wall_t, r=corner_r), wall_h),
        y=(d - wall_t) / 2,
        z=plate_z + plate_t,
    )
    lug = mounting_lug(lug_t, lug_d, bore_d, d / 2, -h / 3, plate_z, slope)
    return s3d.join(plate, wall, lug)


def mounting_lug(thickness, diameter, bore, back, center_z, top, slope):
    radius = diameter / 2
    center_y = back - radius
    tangent_y = center_y - radius / math.sqrt(1 + slope * slope)
    tangent_z = center_z + radius * slope / math.sqrt(1 + slope * slope)
    top_y = tangent_y + slope * (top - tangent_z)
    outline = s3d.poly(
        [
            (top_y, top),
            (back, top),
            (back, center_z),
            s3d.arc(
                center=(center_y, center_z),
                r=radius,
                start=0,
                end=-180 - math.degrees(math.atan(slope)),
            ),
        ]
    )
    lug = s3d.extrude("lug", outline, thickness, both=True)
    lug = s3d.at(lug, rx=90, rz=90)
    return s3d.hole(lug, bore, on=s3d.Frame((thickness / 2, center_y, center_z), normal=(1, 0, 0)))
