import math

import sand3d as s3d


def side_rail_alone():
    b0 = side_rail_body()
    return s3d.assembly("side_rail_alone", b0)


def side_rail_body():
    return s3d.group(
        "side_rail_body",
        s3d.transform(side_rail("side_rail"), x=0, y=0, z=141.26, rx=0, ry=0, rz=0),
    )


def side_rail(
    name,
    length=1171.72,
    thickness=19.05,
    height=282.52,
    bore_d=31.75,
    end_height=63.5,
    end_inset=11.2,
    foot=25.4,
):
    half = length / 2
    low = -height / 2
    high = height / 2
    # Surveyed stations of the shallow underside, in the side elevation.
    underside = s3d.spline(
        [
            (-half + foot, low),
            (-length / 4, -51),
            (0, 9),
            (length / 4, 52),
            (half, high - end_height),
        ]
    )
    outline = s3d.poly(
        [
            (-half, low),
            (-half, low + end_height),
            (half - end_inset, high),
            (half, high - end_height),
            s3d.spline(
                [
                    (half, high - end_height),
                    (length / 4, 52),
                    (0, 9),
                    (-length / 4, -51),
                    (-half + foot, low),
                ]
            ),
            (-half, low),
        ]
    )
    rail = s3d.at(s3d.extrude(name, outline, thickness, both=True), rx=90)
    return rail_bore(rail, bore_d, half - 31.19, high - 41.19, thickness)


def rail_bore(rail, diameter, x, z, thickness):
    return s3d.hole(rail, diameter, on=s3d.Frame((x, -thickness / 2, z), normal=(0, -1, 0)))
