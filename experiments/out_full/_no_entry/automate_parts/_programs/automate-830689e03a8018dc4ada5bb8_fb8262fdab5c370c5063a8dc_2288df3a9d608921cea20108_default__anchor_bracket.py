import math

import sand3d as s3d


def anchor_bracket_alone():
    b0 = anchor_bracket_body()
    return s3d.assembly("anchor_bracket_alone", b0)


def anchor_bracket_body():
    return s3d.group(
        "anchor_bracket_body",
        s3d.transform(anchor_bracket("anchor_bracket"), x=0, y=0, z=10.56, rx=0, ry=0, rz=0),
    )


def anchor_bracket(
    name,
    w=70,
    d=65,
    h=21.12,
    barrel_d=16,
    bore_d=9.27,
    plate_t=5,
    arc_r=50,
    arc_x=10.01,
    arc_y=15.78,
    root_r=3,
    hole_pitch_r=23.69,
):
    base_z = -barrel_d / 2
    top_z = base_z + plate_t
    end_y = math.sqrt(arc_r**2 - (w / 2 + arc_x) ** 2) - arc_y
    left_top = arc_x - math.sqrt(arc_r**2 - (d / 2 + arc_y) ** 2)
    right_top = barrel_d / 2 + plate_t
    start = math.degrees(math.atan2(end_y + arc_y, -w / 2 - arc_x))
    end = math.degrees(math.atan2(d / 2 + arc_y, left_top - arc_x))
    outline = s3d.poly(
        [
            (-w / 2, -end_y),
            (-w / 2, end_y),
            s3d.arc(center=(arc_x, -arc_y), r=arc_r, start=start, end=end),
            (right_top, d / 2),
            (w / 2, end_y),
            (w / 2, -end_y),
            (right_top, -d / 2),
            (left_top, -d / 2),
            s3d.arc(center=(arc_x, arc_y), r=arc_r, start=-end, end=-start),
        ]
    )
    plate = s3d.at(s3d.extrude(name, outline, plate_t), z=base_z)
    plate = add_barrel(plate, d, plate_t, barrel_d, root_r, top_z)
    s3d.hole(plate, bore_d, on=s3d.Frame((plate_t, d / 2, 0), (0, 1, 0)))
    s3d.hole(
        plate,
        2,
        depth=plate_t,
        on=s3d.ring(4, hole_pitch_r, start=math.degrees(math.atan2(13, 19.8))).move(z=top_z),
    )
    return plate


def add_barrel(plate, length, center_x, diameter, r, top_z):
    radius = diameter / 2
    left = center_x - radius - r
    right = center_x + radius + r
    profile = s3d.poly(
        [
            (left, top_z),
            s3d.arc(center=(left, 0), r=r, start=270, end=360),
            s3d.arc(center=(center_x, 0), r=radius, start=180, end=0),
            s3d.arc(center=(right, 0), r=r, start=180, end=270),
        ]
    )
    rib = s3d.at(s3d.extrude("barrel", profile, length, both=True), rx=90)
    return s3d.join(plate, rib)
