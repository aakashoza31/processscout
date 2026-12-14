import math

import sand3d as s3d


def rail_carriage_alone():
    b0 = rail_carriage_body()
    return s3d.assembly("rail_carriage_alone", b0)


def rail_carriage_body():
    return s3d.group(
        "rail_carriage_body",
        s3d.transform(rail_carriage("rail_carriage"), x=0, y=0, z=12, rx=0, ry=0, rz=0),
    )


def rail_carriage(
    name, width=36, length=40, height=24, bore_d=12, edge_r=1, bore_z=-3, flank_angle=40
):
    body = s3d.at(s3d.extrude(name, s3d.rect(width, height, r=edge_r), length, both=True), rx=90)
    body = rail_bore(body, bore_d, length, bore_z)
    body = rail_opening(body, length, height, bore_d, bore_z, edge_r, flank_angle)
    return body


def rail_bore(body, diameter, length, z):
    return s3d.hole(body, diameter, on=s3d.Frame((0, -length / 2, z), (0, -1, 0)))


def rail_opening(body, length, height, diameter, bore_z, radius, angle):
    a = math.radians(angle)
    x = diameter / 4
    z = bore_z - math.sqrt((diameter / 2) ** 2 - x**2)
    bottom = -height / 2
    center_z = bottom + radius
    center_x = x + (z - center_z) * math.tan(a) + radius / math.cos(a)
    outline = s3d.poly(
        [
            (-x, z),
            (x, z),
            s3d.arc(center=(center_x, center_z), r=radius, start=180 + angle, end=270),
            (center_x, bottom - radius),
            (-center_x, bottom - radius),
            (-center_x, bottom),
            s3d.arc(center=(-center_x, center_z), r=radius, start=270, end=360 - angle),
        ]
    )
    tool = s3d.at(s3d.extrude("opening", outline, length, both=True), rx=90)
    return s3d.cut(body, tool)
