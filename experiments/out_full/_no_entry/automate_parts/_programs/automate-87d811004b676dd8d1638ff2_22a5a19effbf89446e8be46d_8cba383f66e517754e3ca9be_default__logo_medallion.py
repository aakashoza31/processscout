import math

import sand3d as s3d


def logo_medallion_alone():
    b0 = logo_medallion_body()
    return s3d.assembly("logo_medallion_alone", b0)


def logo_medallion_body():
    return s3d.group(
        "logo_medallion_body",
        s3d.transform(logo_medallion("logo_medallion"), x=0, y=0, z=31.75, rx=0, ry=0, rz=0),
    )


def logo_medallion(
    name,
    d=63.5,
    t=2.54,
    bore=55.1,
    left_outer=24.36,
    left_inner=18.95,
    right_inner=19.8,
    right_outer=25.55,
    tip_z=-27.27,
):
    disc = s3d.extrude(name, s3d.circle(d), t, both=True)
    r = bore / 2
    cut_segment(disc, r, left_outer, 180)
    cut_segment(disc, r, right_outer, 0)
    left = s3d.poly(
        [
            (-left_inner, 17.5),
            (-left_inner, -math.sqrt(r * r - left_inner * left_inner)),
            s3d.arc(
                center=(0, 0),
                r=r,
                start=180 + math.degrees(math.acos(left_inner / r)),
                end=270 - math.degrees(math.acos(-tip_z / r)),
            ),
            (-2.1, tip_z),
        ]
    )
    right = s3d.poly(
        [
            (right_inner, 17.5),
            (2.65, tip_z),
            s3d.arc(
                center=(0, 0),
                r=r,
                start=270 + math.degrees(math.acos(-tip_z / r)),
                end=360 - math.degrees(math.acos(right_inner / r)),
            ),
            (right_inner, 17.5),
        ]
    )
    top = s3d.poly(
        [
            s3d.arc(center=(0, 0), r=r, start=54, end=124),
            (-10.96, 11),
            (-10.96, 19.2),
            (-7.2, 19.2),
            (0, 0.4),
            (7.4, 19.2),
            (11.32, 19.2),
            (11.32, 8.9),
        ]
    )
    middle = s3d.poly(
        [(-8.54, 16.7), (-8.2, 4.5), (0.5, -18.5), (8.7, 2.5), (8.9, 16.7), (1.2, -3.4), (-1, -3.4)]
    )
    for outline in (left, right, top, middle):
        s3d.pocket(disc, outline)
    return s3d.at(disc, rx=90)


def cut_segment(ob, r, x, angle):
    a = math.degrees(math.acos(x / r))
    profile = s3d.poly([s3d.arc(center=(0, 0), r=r, start=angle - a, end=angle + a)])
    return s3d.pocket(ob, profile)
