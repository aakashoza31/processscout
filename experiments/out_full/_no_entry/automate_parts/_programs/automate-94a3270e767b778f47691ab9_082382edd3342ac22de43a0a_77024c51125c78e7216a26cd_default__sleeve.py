import math

import sand3d as s3d


def sleeve_alone():
    b0 = sleeve_body()
    return s3d.assembly("sleeve_alone", b0)


def sleeve_body():
    return s3d.group(
        "sleeve_body",
        s3d.transform(sleeve("sleeve"), x=0, y=0, z=17.9, rx=0, ry=0, rz=0),
    )


def sleeve(
    name,
    length=113.96,
    diameter=35.8,
    end_bore=22,
    groove_d=29.8,
    groove_width=7.11,
    end_land=5,
    land=3,
    middle_bore=23,
    throat=19,
    throat_length=7.11,
    radial_d=5.05,
    radial_pitch=62.5,
    bevel=0.5,
):
    end = length / 2
    outer = diameter / 2
    inner = end_bore / 2
    groove = groove_d / 2
    middle = middle_bore / 2
    neck = throat / 2
    first = end - end_land
    second = first - groove_width
    third = second - land
    shoulder = third - groove_width
    half = throat_length / 2
    profile = s3d.poly(
        [
            (neck, 0),
            (outer, 0),
            (outer, end - bevel),
            (outer - bevel, end),
            (inner, end),
            (inner, first),
            (groove, first),
            (groove, second),
            (inner, second),
            (inner, third),
            (groove, third),
            (groove, shoulder),
            (middle, shoulder),
            (middle, half + middle - neck),
            (neck, half),
        ]
    )
    body = s3d.at(s3d.revolve(name, profile), ry=90)
    opposite = s3d.transform(s3d.copy(body), mirror="x")
    s3d.join(body, opposite)
    lubrication(body, radial_d, radial_pitch, diameter)
    return body


def lubrication(body, diameter, pitch, outside):
    s3d.hole(
        body,
        diameter,
        depth=outside / 2,
        on=s3d.grid(2, 1, pitch, on=s3d.Frame(origin=(0, 0, outside / 2))),
    )
    s3d.hole(
        body,
        diameter,
        depth=outside / 2,
        on=s3d.grid(2, 1, pitch, on=s3d.Frame(origin=(0, 0, -outside / 2), normal=(0, 0, -1))),
    )
