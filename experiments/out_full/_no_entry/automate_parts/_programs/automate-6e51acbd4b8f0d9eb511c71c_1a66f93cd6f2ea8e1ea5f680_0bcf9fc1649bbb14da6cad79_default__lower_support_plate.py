import math

import sand3d as s3d


def lower_support_plate_alone():
    b0 = lower_support_plate_body()
    return s3d.assembly("lower_support_plate_alone", b0)


def lower_support_plate_body():
    return s3d.group(
        "lower_support_plate_body",
        s3d.transform(
            lower_support_plate("lower_support_plate"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0
        ),
    )


def lower_support_plate(
    name,
    w=121.2,
    d=113.2,
    t=5,
    spine=39.2,
    hub_d=23.2,
    radius=65.82,
    web=2,
    lip=1.6,
    window=28,
    pitch=36,
    screw=2.6,
    pad_d=20,
    arm=9,
):
    hub_x = w / 2 - pad_d / 2
    hy = math.sqrt(radius**2 - hub_x**2)
    outline = support_outline(spine / 2, d / 2, hub_x, hy, arm)
    plate = s3d.at(s3d.extrude(name, outline, web), z=-t / 2)
    hub = s3d.at(s3d.extrude("pad", s3d.circle(pad_d), web), x=hub_x, y=hy, z=-t / 2)
    s3d.join(plate, symmetric_copies(hub))
    rim = s3d.at(s3d.extrude("edge_lip", outline, t - web), z=-t / 2 + web)
    s3d.pocket(rim, s3d.offset(outline, -lip), depth=t - web, on=rim.face("top"))
    tool = s3d.at(s3d.extrude("lip_ends", s3d.circle(pad_d), t), x=hub_x, y=hy, z=-t / 2)
    s3d.cut(rim, symmetric_copies(tool))
    s3d.join(plate, rim)
    add_pad_lips(plate, hub_x, hy, hub_d, lip, web, t)
    add_windows(plate, window, pitch, screw)
    mounting_holes(plate, hub_x, hy, pad_d, screw)
    add_ears(plate, spine, d, web, t, screw)
    return plate


def symmetric_copies(ob):
    other = s3d.transform(s3d.copy(ob), mirror="x")
    return [
        ob,
        other,
        s3d.transform(s3d.copy(ob), mirror="y"),
        s3d.transform(s3d.copy(other), mirror="y"),
    ]


def support_outline(a, b, x, y, arm):
    reach = 2 * arm
    return s3d.poly(
        [
            (a, b),
            (-a, b),
            (-a, y - reach),
            (-x + arm, y + arm / 2),
            (-x - arm / 2, y - arm),
            (-a, arm),
            (-a, -arm),
            (-x - arm / 2, -y + arm),
            (-x + arm, -y - arm / 2),
            (-a, -y + reach),
            (-a, -b),
            (a, -b),
            (a, -y + reach),
            (x - arm, -y - arm / 2),
            (x + arm / 2, -y + arm),
            (a, -arm),
            (a, arm),
            (x + arm / 2, y - arm),
            (x - arm, y + arm / 2),
            (a, y - reach),
        ],
        fillet=2,
    )


def add_pad_lips(ob, x, y, dia, lip, web, t):
    path = s3d.arc(r=dia / 2 - lip / 2, start=180, end=240)
    rib = s3d.at(s3d.extrude("pad_lip", s3d.stroke(path, lip), t - web), x=x, y=y, z=web - t / 2)
    s3d.join(ob, symmetric_copies(rib))
    path2 = s3d.arc(r=dia / 2 - lip / 2, start=0, end=60)
    rib2 = s3d.at(s3d.extrude("pad_lip", s3d.stroke(path2, lip), t - web), x=x, y=y, z=web - t / 2)
    s3d.join(ob, symmetric_copies(rib2))


def add_windows(ob, size, pitch, dia):
    half = size / 2
    inset = 6
    profile = s3d.poly(
        [
            (-half + inset, half),
            (half - inset, half),
            (half - inset, half - inset),
            (half, half - inset),
            (half, -half + inset),
            (half - inset, -half + inset),
            (half - inset, -half),
            (-half + inset, -half),
            (-half + inset, -half + inset),
            (-half, -half + inset),
            (-half, half - inset),
            (-half + inset, half - inset),
        ],
        fillet=1,
    )
    s3d.pocket(ob, profile, on=s3d.grid(1, 3, 0, pitch))
    s3d.hole(ob, dia, on=s3d.grid(2, 2, size - inset, size - inset))
    s3d.hole(ob, dia, on=s3d.grid(2, 2, size - inset, size - inset, on=s3d.Frame((0, pitch, 0))))
    s3d.hole(ob, dia, on=s3d.grid(2, 2, size - inset, size - inset, on=s3d.Frame((0, -pitch, 0))))


def mounting_holes(ob, x, y, diameter, screw):
    frames = s3d.grid(2, 2, 2 * x, 2 * y)
    s3d.hole(ob, 5.2, on=frames)
    for frame in frames:
        s3d.hole(ob, screw, on=s3d.ring(4, diameter / 3, on=frame))


def add_ears(ob, spine, depth, web, t, dia):
    ear_d = 6
    ear = s3d.at(s3d.extrude("ear", s3d.circle(ear_d), web), x=spine / 2 + ear_d / 2, z=-t / 2)
    s3d.join(ob, ear, s3d.transform(s3d.copy(ear), mirror="x"))
    s3d.hole(ob, dia, on=s3d.grid(2, 1, spine + ear_d))
    s3d.hole(ob, dia, on=s3d.grid(2, 2, spine - ear_d, depth - 2 * ear_d))
