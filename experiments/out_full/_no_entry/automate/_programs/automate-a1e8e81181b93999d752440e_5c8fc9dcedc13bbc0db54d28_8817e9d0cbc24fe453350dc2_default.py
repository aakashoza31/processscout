import math
import sand3d as s3d


def hinged_enclosure():
    enclosure = enclosure_body()
    pivoting_handle = swing_handle(
        enclosure, "pivoting_handle", x=-1.63, y=-2.39, z=83.07, rx=92.56, ry=-0.9, rz=-101.27
    )
    return s3d.assembly("hinged_enclosure", enclosure, pivoting_handle)


def swing_handle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pivoting_handle = s3d.at(pivoting_handle_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", pivoting_handle, frame, kind="continuous")
    return pivoting_handle


def enclosure_body():
    mounting_stud_1 = mounting_stud("mounting_stud_1")
    s3d.transform(mounting_stud_1, x=-15.28, y=3.31, z=71.99, rx=-0.9, ry=-2.56, rz=-11.23)
    mounting_stud_2 = mounting_stud("mounting_stud_2")
    s3d.transform(mounting_stud_2, x=67.79, y=-19.91, z=88.59, rx=-0.9, ry=-2.56, rz=-11.23)
    enclosure_cover_piece = enclosure_cover("enclosure_cover")
    s3d.transform(enclosure_cover_piece, x=0.01, y=-0.05, z=57.29, rx=-0.9, ry=-2.56, rz=-11.23)
    mounting_stud_3 = mounting_stud("mounting_stud_3")
    s3d.transform(mounting_stud_3, x=42.49, y=-8.16, z=74.62, rx=-0.9, ry=-2.56, rz=-11.23)
    mounting_stud_4 = mounting_stud("mounting_stud_4")
    s3d.transform(mounting_stud_4, x=14.08, y=-2.52, z=73.32, rx=-0.9, ry=-2.56, rz=-11.23)
    mounting_stud_5 = mounting_stud("mounting_stud_5")
    s3d.transform(mounting_stud_5, x=46.3, y=-15.37, z=104.24, rx=-0.9, ry=-2.56, rz=-11.23)
    mounting_stud_6 = mounting_stud("mounting_stud_6")
    s3d.transform(mounting_stud_6, x=-72.68, y=7.99, z=82.19, rx=-0.9, ry=-2.56, rz=-11.23)
    mounting_stud_7 = mounting_stud("mounting_stud_7")
    s3d.transform(mounting_stud_7, x=-43.69, y=8.95, z=70.69, rx=-0.9, ry=-2.56, rz=-11.23)
    mounting_stud_8 = mounting_stud("mounting_stud_8")
    s3d.transform(mounting_stud_8, x=-52.55, y=4.25, z=99.74, rx=-0.9, ry=-2.56, rz=-11.23)
    mounting_stud_9 = mounting_stud("mounting_stud_9")
    s3d.transform(mounting_stud_9, x=-3.12, y=-5.56, z=101.99, rx=-0.9, ry=-2.56, rz=-11.23)
    return s3d.group(
        "enclosure",
        mounting_stud_1,
        mounting_stud_2,
        enclosure_cover_piece,
        mounting_stud_3,
        mounting_stud_4,
        mounting_stud_5,
        mounting_stud_6,
        mounting_stud_7,
        mounting_stud_8,
        mounting_stud_9,
    )


def pivoting_handle_body(name):
    hinge_tube_piece = hinge_tube(f"{name}_hinge_tube")
    s3d.transform(hinge_tube_piece, y=-52.79, z=-0.04, ry=90)
    bail_handle_piece = bail_handle(f"{name}_bail_handle")
    s3d.transform(bail_handle_piece, y=-26.4, ry=90, rz=90)
    return s3d.group(name, hinge_tube_piece, bail_handle_piece)


def mounting_stud(name, shaft_d=3, shaft_l=3.2, collar_d=3.88, collar_l=1, head_d=5, head_l=2, crown_r=2.05):
    total = head_l + shaft_l + collar_l
    shoulder = -total / 2 + head_l
    shaft = s3d.at(s3d.extrude(name, s3d.circle(shaft_d), shaft_l, both=True), rx=90, y=shoulder + shaft_l / 2)
    collar = s3d.at(s3d.extrude("collar", s3d.circle(collar_d), collar_l, both=True), rx=90, y=total / 2 - collar_l / 2)
    head = crown("head", head_d, head_l, crown_r)
    head = s3d.at(head, rx=-90, y=-total / 2)
    return s3d.join(shaft, collar, head)


def crown(name, diameter, length, radius):
    centre_z = radius
    end_angle = math.degrees(math.asin((length - centre_z) / radius))
    centre_r = diameter / 2 - math.sqrt(radius**2 - (length - centre_z) ** 2)
    outline = s3d.poly(
        [(0, 0), (centre_r, 0), s3d.arc(center=(centre_r, centre_z), r=radius, start=-90, end=end_angle), (0, length)]
    )
    return s3d.revolve(name, outline)


def hinge_tube(name):
    ob = s3d.extrude(name, s3d.circle(15.0), 98.4, both=True)
    s3d.hole(ob, 5.21)
    return s3d.at(ob, ry=90)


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


def bail_handle(name, width=116.96, height=52.8, rod=6.35, bend=3.18):
    path = [
        (width / 2, 0, -height / 2),
        (width / 2, 0, height / 2),
        (-width / 2, 0, height / 2),
        (-width / 2, 0, -height / 2),
    ]
    return s3d.wire(name, path, rod, closed=True, fillet=bend)
