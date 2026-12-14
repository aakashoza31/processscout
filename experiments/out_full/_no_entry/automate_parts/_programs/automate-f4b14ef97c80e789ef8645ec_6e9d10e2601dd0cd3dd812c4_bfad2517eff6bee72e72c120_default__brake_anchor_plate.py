import math

import sand3d as s3d


def brake_anchor_plate_alone():
    b0 = brake_anchor_plate_body()
    return s3d.assembly("brake_anchor_plate_alone", b0)


def brake_anchor_plate_body():
    return s3d.group(
        "brake_anchor_plate_body",
        s3d.transform(brake_anchor_plate("brake_anchor_plate"), x=0, y=0, z=79.5, rx=0, ry=0, rz=0),
    )


def brake_anchor_plate(
    name,
    width=60.04,
    thickness=3.5,
    height=159,
    outer_radius=90,
    crown_radius=24,
    relief_radius=40,
    heel_radius=20,
    bore_d=7.5,
):
    profile = anchor_outline(width, height, outer_radius, crown_radius, relief_radius, heel_radius)
    plate = s3d.extrude(name, profile, thickness, both=True)
    plate = anchor_bores(plate, bore_d)
    return s3d.at(plate, rx=90)


def anchor_outline(width, height, outer_radius, crown_radius, relief_radius, heel_radius):
    # Measured tangent junctions in the X/Z elevation; small intervening steps are edge notches.
    return s3d.poly(
        [
            (-25.8, height / 2),
            (-17.5, height / 2),
            s3d.arc(center=(-59.98, 0), r=outer_radius, start=62, end=35.5),
            (12.1, 49.5),
            (16, 44),
            (18, 45.4),
            s3d.arc(center=(-59.98, 0), r=outer_radius, start=30.3, end=-30.5),
            (14.5, -44.1),
            (13, -53),
            (8, -59),
            (5.5, -57),
            (3, -65),
            s3d.arc(center=(-59.98, 0), r=outer_radius, start=-45.6, end=-62),
            (-23.92, -height / 2),
            s3d.arc(center=(-21.92, -75.5), r=4, start=-90, end=-180),
            (-25.92, -52),
            (-8, -44.8),
            (-8, -38.5),
            (-11.5, -38.5),
            s3d.arc(center=(-14, -37), r=3, start=-30, end=-210),
            s3d.arc(center=(-21.88, -22), r=heel_radius, start=-78, end=-2),
            (0.8, 12),
            s3d.arc(center=(-39.2, 12), r=relief_radius, start=0, end=57),
            s3d.arc(center=(-6.02, 65.9), r=crown_radius, start=-118, end=-214.5),
        ]
    )


def anchor_bores(plate, diameter):
    s3d.hole(plate, diameter, on=(-16.36, -64.66))
    return s3d.hole(plate, diameter, on=(13.1, -16.87))
