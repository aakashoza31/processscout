import math

import sand3d as s3d


def mounting_bracket_alone():
    b0 = mounting_bracket_body()
    return s3d.assembly("mounting_bracket_alone", b0)


def mounting_bracket_body():
    return s3d.group(
        "mounting_bracket_body",
        s3d.transform(mounting_bracket("mounting_bracket"), x=0, y=0, z=25, rx=0, ry=0, rz=0),
    )


def mounting_bracket(
    name, w=63, d=38, h=50, web_h=34, lug_pitch=13.6, lug_t=5.8, pin_d=6, screw_d=3.5
):
    outline = s3d.poly(
        [
            (-w / 2, -d / 2),
            s3d.arc(center=(-37, 11), r=30.5, start=-79.6, end=-49),
            s3d.arc(center=(-17, -2.25), r=10, start=-90, end=0),
            (-7, 1.5),
            s3d.arc(center=(-4.5, -2), r=4.5, start=147, end=90),
            (1, 2.5),
            s3d.arc(center=(1, 11), r=8.5, start=-90, end=20),
            (10.5, 15),
            (14.74, 12.61),
            s3d.arc(center=(9.74, 3.95), r=10, start=60, end=20),
            (29.46, -d / 2),
        ]
    )
    ob = s3d.extrude(name, outline, web_h, both=True)
    add_knuckles(ob, lug_pitch, lug_t, pin_d)
    add_mounts(ob, h, web_h, screw_d)
    return ob


def add_knuckles(ob, pitch, t, pin_d):
    ear = s3d.extrude("knuckle", s3d.circle(16), t, both=True)
    neck = s3d.at(s3d.extrude("neck", s3d.rect(11, 8.5), t, both=True), x=-2.5, y=-4.25)
    s3d.join(ear, neck)
    s3d.hole(ear, pin_d)
    frames = s3d.grid(2, 1, pitch, on=s3d.Frame(origin=(1, 11, 0), normal=(1, 0, 0), up=(0, 1, 0)))
    s3d.join(ob, s3d.at(ear, on=frames, ry=-90))


def add_mounts(ob, h, web_h, screw_d):
    tab_r = (h - web_h) / 4
    tab = s3d.extrude("mount", s3d.circle(tab_r * 2), 6)
    stem = s3d.at(s3d.extrude("stem", s3d.rect(tab_r * 2, tab_r), 6), y=tab_r / 2)
    s3d.join(tab, stem)
    s3d.hole(tab, screw_d)
    lower = s3d.at(tab, on=s3d.Frame(origin=(25.46, -19, -21), normal=(0, 1, 0)))
    other = s3d.transform(s3d.copy(lower), x=-40)
    upper = s3d.transform(s3d.copy(lower), mirror="z")
    s3d.join(ob, lower, other, upper)
    crest = s3d.poly(
        [
            (4, web_h / 2),
            (4, h / 2),
            (11.52, h / 2),
            (11.52, 22),
            s3d.arc(center=(16.52, 22), r=5, start=180, end=360),
            (21.46, 21),
            (25.46, 17),
        ]
    )
    crown = s3d.extrude("upper_land", crest, 6)
    s3d.join(ob, s3d.at(crown, rx=90, y=-13))
    back = s3d.poly(
        [
            (4, 17),
            (4, h / 2),
            (10.76, h / 2),
            (10.76, 22),
            s3d.arc(center=(15.76, 22), r=5, start=180, end=270),
        ]
    )
    s3d.join(ob, s3d.at(s3d.extrude("rear_land", back, 5), rx=90, y=-8.25))
