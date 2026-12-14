import math

import sand3d as s3d


def key_handle_cover_alone():
    b0 = key_handle_cover_body()
    return s3d.assembly("key_handle_cover_alone", b0)


def key_handle_cover_body():
    return s3d.group(
        "key_handle_cover_body",
        s3d.transform(key_handle_cover("key_handle_cover"), x=0, y=0, z=4.85, rx=0, ry=0, rz=0),
    )


def key_handle_cover(name, w=38, d=16.92, t=9.7, wall=2.7, hole_d=5, bow_d=137.54):
    outline = s3d.poly(
        [
            (-w / 2, -8.31),
            (-w / 2, -3.39),
            s3d.arc(center=(-7, -3.39), r=12, start=180, end=75),
            (14.55, 3.44),
            s3d.arc(center=(13, -2.36), r=6, start=75, end=0),
            (w / 2, -8.31),
        ]
    )
    cover = s3d.extrude(name, outline, t, both=True)
    s3d.fillet(cover, 1.5, edges="top")
    s3d.fillet(cover, 1.5, edges="bottom")
    cover = curved_skins(cover, w, bow_d)
    cover = mouth(cover, w, wall)
    cover = eye(cover, hole_d, t)
    return cover


def curved_skins(ob, w, diameter):
    tool = s3d.at(
        s3d.extrude("skin_curve", s3d.circle(diameter), w + 2, both=True), ry=90, y=-0.96, z=72.67
    )
    twin = s3d.transform(s3d.copy(tool), mirror="z")
    return s3d.cut(ob, tool, twin)


def mouth(ob, w, gap):
    profile = s3d.poly(
        [
            (-10, -3.3),
            (-4, -2.1),
            (-3.3, -gap / 2),
            (1.57, -gap / 2),
            (1.57, gap / 2),
            (-3.3, gap / 2),
            (-4, 2.1),
            (-10, 3.3),
        ]
    )
    tool = s3d.at(s3d.extrude("mouth", profile, w, both=True), rx=90, rz=90)
    plan = s3d.poly(
        [
            (-15.3, -10),
            (-15.3, -5),
            (-14.5, -3.63),
            (-13.53, -3.63),
            (-13.53, -0.53),
            s3d.arc(center=(-11.43, -0.53), r=2.1, start=180, end=90),
            (13.43, 1.57),
            s3d.arc(center=(13.43, -0.53), r=2.1, start=90, end=0),
            (15.53, -3.63),
            (16.3, -4),
            (16.8, -10),
        ]
    )
    limit = s3d.extrude("cavity_plan", plan, gap * 4, both=True)
    return s3d.cut(ob, s3d.intersect(tool, limit))


def eye(ob, d, t):
    s3d.hole(ob, d, on=s3d.Frame((9.43, -3.63, t / 2)), csk=(d + 2, 90))
    s3d.hole(ob, d, on=s3d.Frame((9.43, -3.63, -t / 2), normal=(0, 0, -1)), csk=(d + 2, 90))
    return ob
