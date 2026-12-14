import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=4, rx=0, ry=0, rz=0),
    )


def mounting_plate(
    name, width=60, depth=60, thickness=8, small_bore=10, center_bore=20, edge_radius=6.915
):
    plate = rounded_plate(name, width, depth, thickness, edge_radius)
    s3d.hole(plate, center_bore)
    s3d.hole(
        plate, small_bore, on=s3d.grid(2, 1, width - 2 * small_bore).move(y=depth / 2 - small_bore)
    )
    return plate


def rounded_plate(name, width, depth, thickness, radius):
    cy = -depth / 2 + radius
    cz = thickness / 2 - radius
    outline = s3d.poly(
        [
            (-depth / 2, -thickness / 2),
            (depth / 2, -thickness / 2),
            (depth / 2, thickness / 2),
            (cy, thickness / 2),
            s3d.arc(center=(cy, cz), r=radius, start=90, end=180),
        ]
    )
    return s3d.at(s3d.extrude(name, outline, width, both=True), rx=90, rz=90)
