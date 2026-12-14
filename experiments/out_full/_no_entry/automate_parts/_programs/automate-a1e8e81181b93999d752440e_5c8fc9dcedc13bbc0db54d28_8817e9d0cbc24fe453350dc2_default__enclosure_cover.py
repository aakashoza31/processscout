import math

import sand3d as s3d


def enclosure_cover_alone():
    b0 = enclosure_cover_body()
    return s3d.assembly("enclosure_cover_alone", b0)


def enclosure_cover_body():
    return s3d.group(
        "enclosure_cover_body",
        s3d.transform(enclosure_cover("enclosure_cover"), x=0, y=0, z=53.59, rx=0, ry=0, rz=0),
    )


def enclosure_cover(name, w=161.18, d=19.83, h=107.18, t=2, panel_w=131.8, panel_h=80, corner=22):
    back = -6.32
    flange = s3d.at(s3d.extrude(name, s3d.rect(w, h, r=corner), 3, both=True), rx=90, y=back)
    mounting_holes(flange, w, h)
    s3d.pocket(flange, s3d.rect(panel_w - 8, panel_h - 4, r=4), on=flange.face("-Y"))
    cover = cover_shell("cover", panel_w, panel_h, d, t, back)
    s3d.join(flange, cover)
    top_lip(flange, panel_w - 10, t, back)
    bosses(flange, w, h, back)
    return flange


def mounting_holes(ob, w, h):
    face = ob.face("-Y")
    s3d.hole(ob, 5, on=s3d.grid(2, 2, w - 24, h - 18, on=face))
    s3d.hole(ob, 5, on=s3d.grid(2, 1, w - 18, on=face))
    s3d.hole(ob, 5, on=s3d.grid(2, 1, 46, on=face.move(y=h / 2 - 9)))
    s3d.hole(ob, 5, on=face.move(y=-h / 2 + 9))


def cover_shell(name, w, h, d, t, back):
    end = h / 2 - 2
    upper = 3
    outer_profile = s3d.poly(
        [
            (end, back),
            (end, -3),
            s3d.spline([(end, -3), (end - 2, 5), (end - 8, d / 2)]),
            (-10, upper),
            (-31, upper),
            s3d.spline([(-31, upper), (-36, 0), (-37, back)]),
            (-37, back - t),
            (end, back - t),
        ]
    )
    outer = s3d.at(s3d.extrude(name, outer_profile, w, both=True), ry=90)
    inner_profile = s3d.poly(
        [
            (end - t, back - 4),
            (end - t, -3),
            s3d.spline([(end - t, -3), (end - 4, 4), (end - 8, d / 2 - t)]),
            (-10, upper - t),
            (-31, upper - t),
            s3d.spline([(-31, upper - t), (-34, -2), (-35, back)]),
            (-35, back - 4),
        ]
    )
    inner = s3d.at(s3d.extrude("inside", inner_profile, w - 8, both=True), ry=90)
    return s3d.cut(outer, inner)


def top_lip(ob, w, t, back):
    profile = s3d.poly(
        [
            (-35, back),
            s3d.spline([(-35, back), (-30, back - 3), (-23, back - 2), (-19, -2)]),
            (-10, -2),
            (-10, 0),
            (-19, 0),
            s3d.spline([(-19, 0), (-24, back), (-30, back - 1), (-35, back + t)]),
        ]
    )
    lip = s3d.at(s3d.extrude("rolled lip", profile, w, both=True), ry=90)
    s3d.join(ob, lip)
    strip = s3d.at(s3d.extrude("strip", s3d.rect(w - 7, 10, r=3), t), rx=90, y=-1, z=17)
    s3d.hole(strip, 3, on=s3d.grid(4, 1, (w - 14) / 3, on=strip.face("-Y").move(y=17)))
    s3d.join(ob, strip)


def bosses(ob, w, h, back):
    top = s3d.Frame((0, back - 1.5, h / 2 - 9), normal=(0, -1, 0))
    side = s3d.Frame((0, back - 1.5, h / 2 - 26), normal=(0, -1, 0))
    boss = s3d.cylinder("boss", 7, 2)
    s3d.hole(boss, 3, on=boss.face("top"), cbore=(5, 1))
    s3d.join(ob, s3d.at(boss, on=s3d.grid(3, 1, (w - 60) / 2, on=top)))
    other = s3d.cylinder("side boss", 7, 2)
    s3d.hole(other, 3, on=other.face("top"), cbore=(5, 1))
    s3d.join(ob, s3d.at(other, on=s3d.grid(2, 1, w - 17, on=side)))
