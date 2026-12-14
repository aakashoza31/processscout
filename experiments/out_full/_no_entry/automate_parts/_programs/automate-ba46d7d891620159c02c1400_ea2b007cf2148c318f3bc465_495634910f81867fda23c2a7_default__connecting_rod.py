import math

import sand3d as s3d


def connecting_rod_alone():
    b0 = connecting_rod_body()
    return s3d.assembly("connecting_rod_alone", b0)


def connecting_rod_body():
    return s3d.group(
        "connecting_rod_body",
        s3d.transform(connecting_rod("connecting_rod"), x=0, y=0, z=12.5, rx=0, ry=0, rz=0),
    )


def connecting_rod(
    name,
    length=239.63,
    width=90,
    thick=25,
    small_d=35,
    small_bore=25,
    big_d=60,
    big_bore=50,
    web_thick=12,
    shank_width=25,
    lug_length=15,
    lug_d=12,
    bolt_d=6,
    end_offset=0.28,
    blend_offset=49.11,
):
    small_x = -length / 2 + small_d / 2
    end_x = length / 2
    big_x = end_x - end_offset
    blend_x = big_x - blend_offset
    blend_radius = big_d / 2
    blend_y = shank_width / 2 + blend_radius
    angle = math.degrees(math.asin(shank_width / 2 / blend_radius))
    transition_x = blend_x + math.sqrt(blend_radius**2 - (shank_width / 2) ** 2)
    profile = s3d.poly(
        [
            (small_x, shank_width / 2),
            (blend_x, shank_width / 2),
            s3d.arc(center=(blend_x, blend_y), r=blend_radius, start=-90, end=-angle),
            (end_x, big_d / 2),
            (end_x, -big_d / 2),
            (transition_x, -big_d / 2),
            s3d.arc(center=(blend_x, -blend_y), r=blend_radius, start=angle, end=90),
            (small_x, -shank_width / 2),
        ]
    )
    rod = s3d.extrude(name, profile, web_thick, both=True)
    small = s3d.at(s3d.extrude("small_end", s3d.circle(small_d), thick, both=True), x=small_x)
    big = s3d.at(s3d.extrude("big_end", s3d.circle(big_d), thick, both=True), x=big_x)
    trim = s3d.at(
        s3d.extrude("open_side", s3d.rect(big_d, big_d * 2), thick * 2, both=True),
        x=end_x + big_d / 2,
    )
    big = s3d.cut(big, trim)
    rod = s3d.join(rod, small, big)
    rod = end_bores(rod, small_x, big_x, small_bore, big_bore)
    rod = clamp_lugs(rod, end_x, width, lug_length, lug_d, bolt_d)
    return shank_recess(rod, small_x, blend_x, web_thick, shank_width)


def end_bores(rod, small_x, big_x, small_d, big_d):
    rod = s3d.hole(rod, small_d, on=(small_x, 0))
    return s3d.hole(rod, big_d, on=(big_x, 0))


def clamp_lugs(rod, end_x, width, length, d, bore):
    frame = s3d.Frame((end_x - length, width / 2 - d / 2 - bore / 2, 0), (1, 0, 0), up=(0, 0, 1))
    lug = s3d.extrude("clamp", s3d.slot(d + bore, d), length, on=frame)
    rod = s3d.join(rod, lug, s3d.transform(s3d.copy(lug), mirror="y"))
    bolt_frame = s3d.Frame((end_x, 0, 0), (1, 0, 0), up=(0, 0, 1))
    return s3d.hole(rod, bore, on=s3d.grid(2, 1, width - d, on=bolt_frame))


def shank_recess(rod, small_x, big_x, t, w):
    span = big_x - small_x - w
    for side in (-1, 1):
        rod = s3d.pocket(
            rod,
            s3d.slot(span, w * 0.6),
            depth=t / 4,
            on=s3d.Frame(((small_x + big_x) / 2, 0, side * t / 2), (0, 0, side)),
        )
    return rod
