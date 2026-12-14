import math

import sand3d as s3d


def top_cover_alone():
    b0 = top_cover_body()
    return s3d.assembly("top_cover_alone", b0)


def top_cover_body():
    return s3d.group(
        "top_cover_body",
        s3d.transform(top_cover("top_cover"), x=0, y=0, z=5.7, rx=0, ry=0, rz=0),
    )


def top_cover(name, w=93.92, d=113.2, t=11.0, neck=19.6, end_radius=5.6, bevel=3.0):
    a = w / 2
    h = d / 2
    inner = 7.7
    outer = 27.4
    tip_x = 38.5
    tip_y = 40.6
    end_y = 30.5
    profile = s3d.poly(
        [
            (-neck, h),
            (neck, h),
            (neck, outer),
            (tip_x, tip_y),
            (a, end_y),
            (neck, inner),
            (neck, -inner),
            (a, -end_y),
            (tip_x, -tip_y),
            (neck, -outer),
            (neck, -h),
            (-neck, -h),
            (-neck, -outer),
            (-tip_x, -tip_y),
            (-a, -end_y),
            (-neck, -inner),
            (-neck, inner),
            (-a, end_y),
            (-tip_x, tip_y),
            (-neck, outer),
        ],
        fillet=2,
    )
    cover = s3d.extrude(name, profile, t, both=True)
    return upper_bevel(cover, bevel)


def upper_bevel(cover, width):
    return s3d.chamfer(cover, width, d2=width * 3**0.5, edges="top")
