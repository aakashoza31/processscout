import math

import sand3d as s3d


def operating_lever_alone():
    b0 = operating_lever_body()
    return s3d.assembly("operating_lever_alone", b0)


def operating_lever_body():
    return s3d.group(
        "operating_lever_body",
        s3d.transform(operating_lever("operating_lever"), x=0, y=0, z=30.03, rx=0, ry=0, rz=0),
    )


def operating_lever(
    name, w=118.04, d=50.8, h=60.06, eye_d=15.88, pin_d=3.17, gap=19.05, slot_d=9.53
):
    crown = (-26.56, -51.83)
    saddle = (-27.94, 45.2)
    upper = (-18.13, 83.47)
    nose = (w / 2 - 6.6 / 2, h / 2 - 6.6 / 2)
    lower = (0.4, 49.08)
    heel = (13.08, -20.5)
    arch = (-27.94, -33.47)
    eye = (-51.05, -21.9)
    rc = 93.22 / 2
    rs = 101.6 / 2
    ru = 179.22 / 2
    rn = 6.6 / 2
    rl = 125.93 / 2
    rh = 15.54 / 2
    ra = 38.1 / 2
    a = circle_meeting(crown, rc, eye, eye_d / 2, (-56, -16))
    b = circle_meeting(crown, rc, saddle, rs, (-34, -6))
    c = circle_meeting(saddle, rs, upper, ru, (-28, -6))
    e = circle_meeting(upper, ru, nose, rn, (53, 29))
    f = circle_meeting(nose, rn, lower, rl, (59, 25))
    g = circle_meeting(lower, rl, heel, rh, (11, -13))
    outline = s3d.poly(
        [
            curve(crown, rc, a, b, True),
            curve(saddle, rs, b, c, False),
            curve(upper, ru, c, e, False),
            curve(nose, rn, e, f, True),
            curve(lower, rl, f, g, True),
            curve(heel, rh, g, (heel[0] - rh, -20.77), False),
            (-13.74, -20.77),
            curve(arch, ra, (-13.74, -20.77), (-42.14, -20.77), False),
            (-43.5, -24.35),
            curve(eye, eye_d / 2, (-43.5, -24.35), a, True),
        ]
    )
    ob = s3d.at(s3d.extrude(name, outline, d, both=True), rx=90)
    ob = pin_hole(ob, pin_d, d, eye)
    ob = s3d.hole(
        ob, eye_d + 0.2, on=s3d.Frame((eye[0], -gap / 2, eye[1]), normal=(0, -1, 0)), depth=gap
    )
    return underside_slot(ob, w, h, slot_d)


def circle_meeting(c, r, k, t, hint):
    dx = k[0] - c[0]
    dy = k[1] - c[1]
    distance = math.hypot(dx, dy)
    along = (r * r - t * t + distance * distance) / (2 * distance)
    height = math.sqrt(max(0, r * r - along * along))
    x = c[0] + along * dx / distance
    y = c[1] + along * dy / distance
    p = (x - height * dy / distance, y + height * dx / distance)
    q = (x + height * dy / distance, y - height * dx / distance)
    return min((p, q), key=lambda pt: math.dist(pt, hint))


def curve(center, r, start, end, clockwise):
    a = math.degrees(math.atan2(start[1] - center[1], start[0] - center[0]))
    b = math.degrees(math.atan2(end[1] - center[1], end[0] - center[0]))
    if clockwise and b > a:
        b -= 360
    if not clockwise and b < a:
        b += 360
    return s3d.arc(center=center, r=r, start=a, end=b)


def pin_hole(ob, diameter, width, center):
    return s3d.hole(
        ob, diameter, on=s3d.Frame((center[0], -width / 2, center[1]), normal=(0, -1, 0))
    )


def underside_slot(ob, width, height, diameter):
    stop = -10.56
    head = s3d.at(
        s3d.box("slot head", width, diameter * 1.5, diameter * 2 / 3), x=stop + width / 2, z=-17.6
    )
    stem = s3d.at(
        s3d.extrude("slot stem", s3d.slot(width, diameter), height + 0.02),
        x=-4.21 + (width - diameter) / 2,
        z=-17.6 - height,
    )
    return s3d.cut(ob, s3d.join(head, stem))
