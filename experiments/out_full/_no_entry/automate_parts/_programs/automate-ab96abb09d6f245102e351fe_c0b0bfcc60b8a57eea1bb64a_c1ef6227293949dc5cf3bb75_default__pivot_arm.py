import math

import sand3d as s3d


def pivot_arm_alone():
    b0 = pivot_arm_body()
    return s3d.assembly("pivot_arm_alone", b0)


def pivot_arm_body():
    return s3d.group(
        "pivot_arm_body",
        s3d.transform(pivot_arm("pivot_arm"), x=0, y=0, z=78.42, rx=0, ry=0, rz=0),
    )


def pivot_arm(
    name,
    w=100.2,
    t=6.35,
    h=156.85,
    boss_d=25.4,
    waist_d=76.2,
    upper_pitch=39.37,
    waist_x=-30.27,
    waist_z=-44.28,
    web_angle=30,
    lower_angle=26.565,
    middle_x=9.86,
    middle_z=-11.68,
):
    r = boss_d / 2
    a = (-w / 2 + r, h / 2 - r)
    b = (a[0], a[1] - upper_pitch)
    c = (-a[0], -a[1])
    d = (waist_x, waist_z)
    theta = tangent_angle(b, d, r + waist_d / 2, False)
    phi = tangent_angle(c, d, r + waist_d / 2, True)
    start = radial(a, r, web_angle)
    end = radial(c, r, lower_angle)
    m1 = -1 / math.tan(math.radians(web_angle))
    m2 = -1 / math.tan(math.radians(lower_angle))
    x = (end[1] - start[1] + m1 * start[0] - m2 * end[0]) / (m1 - m2)
    corner = (x, start[1] + m1 * (x - start[0]))
    outline = s3d.poly(
        [
            start,
            s3d.arc(center=a, r=r, start=web_angle, end=180),
            (b[0] - r, b[1]),
            s3d.arc(center=b, r=r, start=180, end=theta),
            radial(d, waist_d / 2, theta - 180),
            s3d.arc(center=d, r=waist_d / 2, start=theta - 180, end=phi - 180),
            radial(c, r, phi),
            s3d.arc(center=c, r=r, start=phi, end=360 + lower_angle),
            corner,
        ]
    )
    arm = s3d.at(s3d.extrude(name, outline, t, both=True), rx=90)
    for point in (a, b, c, (middle_x, middle_z)):
        drill(arm, t, point)
    return arm


def radial(center, r, angle):
    return (
        center[0] + r * math.cos(math.radians(angle)),
        center[1] + r * math.sin(math.radians(angle)),
    )


def tangent_angle(p, q, separation, positive):
    dx = q[0] - p[0]
    dz = q[1] - p[1]
    base = math.atan2(dz, dx)
    delta = math.acos(separation / math.hypot(dx, dz))
    return math.degrees(base + delta if positive else base - delta) % 360


def drill(arm, d, point):
    return s3d.hole(arm, d, on=s3d.Frame((point[0], 0, point[1]), normal=(0, 1, 0)))
