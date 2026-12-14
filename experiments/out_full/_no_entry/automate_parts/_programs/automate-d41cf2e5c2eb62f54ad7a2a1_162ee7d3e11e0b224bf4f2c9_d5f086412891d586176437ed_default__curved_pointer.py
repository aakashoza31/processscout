import math

import sand3d as s3d


def curved_pointer_alone():
    b0 = curved_pointer_body()
    return s3d.assembly("curved_pointer_alone", b0)


def curved_pointer_body():
    return s3d.group(
        "curved_pointer_body",
        s3d.transform(curved_pointer("curved_pointer"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def curved_pointer(
    name,
    t=25.4,
    bore_d=48.26,
    upper_d=217.73,
    lower_d=246.94,
    right_lower_d=152.82,
    right_upper_d=170.51,
):
    a = (-0.9, -78.41)
    b = (5.15, 93.56)
    c = (14.24, 45.52)
    d = (10.66, -54.37)
    ra, rb, rc, rd = upper_d / 2, lower_d / 2, right_lower_d / 2, right_upper_d / 2
    left = circle_meeting(a, ra, b, rb, -1)
    upper = circle_meeting(a, ra, d, rd, -1)
    lower = circle_meeting(b, rb, c, rc, -1)
    right = circle_meeting(d, rd, c, rc, 1)
    outline = s3d.poly(
        [
            outline_arc(d, rd, right, upper),
            outline_arc(a, ra, upper, left),
            outline_arc(b, rb, left, lower),
            outline_arc(c, rc, lower, right),
        ]
    )
    plate = s3d.extrude(name, outline, t, both=True)
    return pointer_bore(plate, bore_d, 1.81, 0.46)


def circle_meeting(p, r, q, s, side):
    dx, dy = q[0] - p[0], q[1] - p[1]
    distance = math.hypot(dx, dy)
    along = (r * r - s * s + distance * distance) / (2 * distance)
    across = math.sqrt(r * r - along * along)
    return (
        p[0] + along * dx / distance + side * across * abs(dy) / distance,
        p[1] + along * dy / distance - side * across * dx * (1 if dy > 0 else -1) / distance,
    )


def outline_arc(center, radius, start, end):
    first = math.degrees(math.atan2(start[1] - center[1], start[0] - center[0]))
    last = math.degrees(math.atan2(end[1] - center[1], end[0] - center[0]))
    return s3d.arc(center=center, r=radius, start=first, end=first + (last - first) % 360)


def pointer_bore(plate, diameter, x, y):
    return s3d.hole(plate, diameter, on=(x, y))
