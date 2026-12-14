import math

import sand3d as s3d


def motor_mount_bracket_alone():
    b0 = motor_mount_bracket_body()
    return s3d.assembly("motor_mount_bracket_alone", b0)


def motor_mount_bracket_body():
    return s3d.group(
        "motor_mount_bracket_body",
        s3d.transform(
            motor_mount_bracket("motor_mount_bracket"), x=0, y=0, z=13.4, rx=0, ry=0, rz=0
        ),
    )


def motor_mount_bracket(
    name,
    width=32.5,
    depth=42,
    height=26.8,
    top_t=7,
    foot_t=5,
    web_t=8.5,
    lip=4,
    small_d=3.4,
    large_d=4.4,
    pitch=31,
    notch_d=22,
    relief=1,
):
    outer = width / 2 - lip
    inner = outer - web_t
    top_z = height / 2 - relief
    plate = s3d.transform(
        s3d.extrude(name, s3d.rect(width - lip, depth), top_t, both=True),
        x=-lip / 2,
        z=top_z - top_t / 2,
    )
    web = s3d.transform(
        s3d.extrude("web", s3d.rect(web_t, depth), height - relief, both=True),
        x=(outer + inner) / 2,
        z=-relief / 2,
    )
    foot = s3d.transform(
        s3d.extrude("foot", s3d.rect(web_t + lip, depth), foot_t, both=True),
        x=(inner + width / 2) / 2,
        z=-height / 2 + foot_t / 2,
    )
    plate = s3d.join(plate, web, foot, raised_mark(width, top_z, relief))
    plate = bracket_bores(plate, small_d, large_d, pitch, top_z)
    plate = s3d.hole(plate, notch_d, on=s3d.Frame((24.35, 0, -height / 2 + foot_t)), depth=foot_t)
    return plate


def bracket_bores(ob, small_d, large_d, pitch, top_z):
    ob = s3d.hole(ob, small_d, on=s3d.grid(1, 2, 0, pitch, on=s3d.Frame((8.85, 0, top_z))))
    return s3d.hole(ob, large_d, on=s3d.grid(1, 2, 0, pitch, on=s3d.Frame((-6.25, 0, top_z))))


def raised_mark(width, z, t):
    left = -width / 2
    outline = s3d.poly(
        [
            (left, 9.51),
            (12, 9.51),
            (12, 0),
            s3d.spline([(12, 0), (11, -5), (8, -9), (3, -10), (-1, -9), (-4, -5)]),
            (left, -13),
            (left, -6.5),
            (-5.5, 0.3),
            (-5.5, 3.5),
            (left, 3.5),
        ]
    )
    mark = s3d.at(s3d.extrude("raised_mark", outline, t), z=z)
    opening = s3d.poly(
        [
            (-0.5, 3.5),
            (7.3, 3.5),
            s3d.spline([(7.3, 3.5), (7, -1), (5.5, -3.5), (3, -4), (0.5, -3), (-0.5, 0)]),
            (-0.5, 3.5),
        ]
    )
    return s3d.pocket(mark, opening, depth=t, on=s3d.Frame((0, 0, z + t)))
