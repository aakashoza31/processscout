import math

import sand3d as s3d


def side_link_alone():
    b0 = side_link_body()
    return s3d.assembly("side_link_alone", b0)


def side_link_body():
    return s3d.group(
        "side_link_body",
        s3d.transform(side_link("side_link"), x=0, y=0, z=5.83, rx=0, ry=0, rz=0),
    )


def side_link(name, length=95.71, width=11.3, height=11.65, sheet=0.5, floor_t=1, end_radius=3.2):
    low = -height / 2
    wall = side_plate("side", length, height, sheet, end_radius)
    wall = s3d.at(wall, y=-(width - sheet) / 2)
    other = s3d.transform(s3d.copy(wall), mirror="y")
    floor = s3d.at(
        s3d.extrude(name, s3d.rect(length - end_radius, width), floor_t), x=-end_radius / 2, z=low
    )
    floor = floor_bores(floor, 7.02, 3.94)
    cap = s3d.at(
        s3d.extrude("return", s3d.rect(sheet, (width - 1.5) / 2), height),
        x=-(length - sheet) / 2,
        y=(width + 1.5) / 4,
        z=low,
    )
    cap_other = s3d.transform(s3d.copy(cap), mirror="y")
    return s3d.join(floor, wall, other, cap, cap_other)


def side_plate(name, length, height, sheet, radius):
    low = -height / 2
    end_x = length / 2 - radius
    end_z = low + radius
    outline = s3d.poly(
        [
            (-length / 2, low),
            (end_x, low),
            s3d.arc(center=(end_x, end_z), r=radius, start=-90, end=90),
            (26, 2.25),
            (-20.5, 2.25),
            (-25, height / 2),
            (-length / 2, height / 2),
        ]
    )
    plate = s3d.extrude(name, outline, sheet, both=True)
    plate = s3d.hole(plate, 3.6, on=(-44.15, -1.63))
    plate = s3d.hole(plate, 3.2, on=(end_x, end_z))
    plate = s3d.hole(plate, 2.5, on=(-41.65, 2.95))
    plate = s3d.pocket(plate, s3d.rect(42.3, 1.2), on=s3d.Frame((-20.5, -1.03, 0)))
    return s3d.at(plate, rx=90)


def floor_bores(ob, large, small):
    ob = s3d.hole(ob, large, on=s3d.grid(2, 1, 83.96, on=s3d.Frame((-0.73, 0.25, 0))))
    return s3d.hole(ob, small, on=s3d.grid(2, 1, 59.9, on=s3d.Frame((-0.73, 0.25, 0))))
