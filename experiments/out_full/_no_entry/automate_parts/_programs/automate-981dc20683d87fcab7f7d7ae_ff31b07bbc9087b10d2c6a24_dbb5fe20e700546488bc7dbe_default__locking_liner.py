import math

import sand3d as s3d


def locking_liner_alone():
    b0 = locking_liner_body()
    return s3d.assembly("locking_liner_alone", b0)


def locking_liner_body():
    return s3d.group(
        "locking_liner_body",
        s3d.transform(locking_liner("locking_liner"), x=0, y=0, z=2.36, rx=0, ry=0, rz=0),
    )


def locking_liner(
    name,
    w=53.01,
    d=33.52,
    t=4.72,
    end_d=4.06,
    outer_d=56.21,
    inner_d=36.88,
    sweep_d=37.67,
    tip_d=39.79,
):
    outer = (-0.6, 5.69)
    inner = (4.34, 1.49)
    sweep = (7.12, -6.09)
    tip = (30.49, -2.81)
    cap = (-w / 2 + end_d / 2, d / 2 - end_d / 2)
    top_y = d / 2
    lip_y = top_y - end_d
    r = outer_d / 2
    outer_low = (w / 2, outer[1] - math.sqrt(r * r - (w / 2 - outer[0]) ** 2))
    outer_tip = circle_meet(outer, r, tip, tip_d / 2, False)
    inner_tip = circle_meet(inner, inner_d / 2, tip, tip_d / 2, False)
    inner_join = circle_meet(inner, inner_d / 2, sweep, sweep_d / 2, True)
    lip = (sweep[0] + math.sqrt((sweep_d / 2) ** 2 - (lip_y - sweep[1]) ** 2), lip_y)
    # The straight back is normal to the measured oblique plane.
    corner_x = w / 2 - (top_y - 5.8) * 0.68 / 0.73
    outline = s3d.poly(
        [
            (cap[0], top_y),
            (corner_x, top_y),
            (w / 2, 5.8),
            outer_low,
            circle_run(outer, r, outer_low, outer_tip, False),
            circle_run(tip, tip_d / 2, outer_tip, inner_tip, False),
            circle_run(inner, inner_d / 2, inner_tip, inner_join, True),
            circle_run(sweep, sweep_d / 2, inner_join, lip, True),
            (cap[0], lip_y),
            s3d.arc(center=cap, r=end_d / 2, start=270, end=90),
        ]
    )
    return s3d.extrude(name, outline, t, both=True)


def circle_meet(a, ra, b, rb, upper):
    dx, dy = b[0] - a[0], b[1] - a[1]
    span = math.hypot(dx, dy)
    along = (ra * ra - rb * rb + span * span) / (2 * span)
    rise = math.sqrt(ra * ra - along * along)
    sign = 1 if upper else -1
    return (
        a[0] + along * dx / span - sign * rise * dy / span,
        a[1] + along * dy / span + sign * rise * dx / span,
    )


def circle_run(center, r, start, end, ccw):
    a = math.degrees(math.atan2(start[1] - center[1], start[0] - center[0]))
    b = math.degrees(math.atan2(end[1] - center[1], end[0] - center[0]))
    if ccw and b < a:
        b += 360
    if not ccw and b > a:
        b -= 360
    return s3d.arc(center=center, r=r, start=a, end=b)
