import math

import sand3d as s3d


def turret_alone():
    b0 = turret_body()
    return s3d.assembly("turret_alone", b0)


def turret_body():
    return s3d.group(
        "turret_body",
        s3d.transform(turret("turret"), x=0, y=0, z=41.8, rx=0, ry=0, rz=0),
    )


def turret(
    name,
    w=104.33,
    d=113.1,
    h=83.6,
    barrel_d=47,
    bore_d=41.5,
    barrel_l=73,
    wall=3,
    lug_d=20,
    hole_d=4.32,
):
    cx = 17.89
    cz = h / 2 - 18.25
    ob = s3d.at(
        s3d.extrude(name, s3d.circle(barrel_d), barrel_l, both=True), x=cx, y=-20, z=cz, rx=90
    )
    s3d.hole(ob, bore_d, on=s3d.Frame((cx, -d / 2, cz), (0, -1, 0)))
    trim_barrel(ob, cz, w, d)
    s3d.join(
        ob,
        make_web(cx, cz, barrel_d, bore_d, wall),
        make_lugs(cx, h / 2 + 22.75, lug_d, hole_d),
        make_arm(w, h / 2, hole_d),
    )
    return s3d.transform(ob, z=-h / 2)


def trim_barrel(ob, z, w, d):
    outline = [(-26, -w), (d, -w), (d, z), (-3.5, z), (-26, 0)]
    tool = s3d.at(s3d.extrude("underside", s3d.poly(outline), w, both=True), rx=90, rz=90)
    s3d.cut(ob, tool)


def make_web(cx, cz, d, bore, t):
    r = d / 2
    outline = [
        (cx - r, cz),
        (cx + r, cz),
        (cx + r, cz + 20),
        (cx + r - 10, cz + 30),
        (cx - r, cz + 30),
    ]
    ob = s3d.at(s3d.extrude("web", s3d.poly(outline), 20, both=True), rx=90, y=6.5)
    s3d.hole(ob, bore, on=s3d.Frame((cx, 16.5, cz), (0, 1, 0)))
    lip = s3d.at(
        s3d.extrude("front saddle", s3d.poly(outline), t, both=True), rx=90, y=16.5 - t / 2
    )
    s3d.hole(lip, 30, on=s3d.Frame((cx, 16.5, cz + 1), (0, 1, 0)))
    s3d.join(ob, lip)
    return ob


def make_lugs(cx, z, d, hd):
    ear = make_ear(cx - 20.25, z, d, 6.5)
    s3d.join(ear, make_ear(cx, z, d, 18))
    tab = s3d.at(s3d.extrude("tab", s3d.rect(15, 7), 36, both=True), x=cx, y=13, z=z + 1)
    s3d.join(ear, tab)
    s3d.hole(ear, hd, on=s3d.Frame((cx, 20, z + 15), (0, 1, 0)))
    s3d.hole(ear, hd, on=s3d.Frame((cx, 20, z + 6), (0, 1, 0)))
    s3d.hole(ear, hd, on=s3d.Frame((-10, 6.5, z), (1, 0, 0)))
    return ear


def make_ear(x, z, d, t):
    ob = s3d.at(s3d.extrude("ear", s3d.rect(t, d), 16), x=x, y=6.5, z=z - 16)
    cap = s3d.at(s3d.extrude("cap", s3d.circle(d), t, both=True), x=x, y=6.5, z=z, ry=90)
    return s3d.join(ob, cap)


def make_arm(w, z, hd):
    end = -52.11
    ob = s3d.at(
        s3d.extrude("back", s3d.rect(46.5, 29), 2.5, both=True),
        x=end + 46.5 / 2,
        y=-2.25,
        z=z + 3,
        rx=90,
    )
    outline = [
        (end, -3.5),
        (-5.61, -3.5),
        (-5.61, 7.5),
        (-14, 7.5),
        (-22.11, 23),
        (-22.11, 56.5),
        (-37.11, 56.5),
        (-37.11, 2),
        (end, 0),
    ]
    base = s3d.at(s3d.extrude("arm", s3d.poly(outline), 4.5), z=z - 11.25)
    s3d.join(ob, base)
    root = s3d.at(s3d.extrude("root", s3d.rect(21.5, 8.5), 24), x=-16.36, y=3.25, z=z - 6.75)
    s3d.join(ob, root)
    tip = s3d.at(s3d.extrude("end lug", s3d.rect(5, 8), 23), x=-24.61, y=52.5, z=z - 6.75)
    s3d.join(ob, tip)
    s3d.hole(
        ob, hd, on=s3d.grid(1, 2, px=0, py=9.5, on=s3d.Frame((-30, 51.97, z + 6.75), (1, 0, 0)))
    )
    return ob
