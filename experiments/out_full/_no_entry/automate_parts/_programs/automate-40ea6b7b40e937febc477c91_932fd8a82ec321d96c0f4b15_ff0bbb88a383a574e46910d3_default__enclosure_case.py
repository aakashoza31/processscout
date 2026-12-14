import math

import sand3d as s3d


def enclosure_case_alone():
    b0 = enclosure_case_body()
    return s3d.assembly("enclosure_case_alone", b0)


def enclosure_case_body():
    return s3d.group(
        "enclosure_case_body",
        s3d.transform(enclosure_case("enclosure_case"), x=0, y=0, z=12.5, rx=0, ry=0, rz=0),
    )


def enclosure_case(
    name, w=53, d=63, h=25, t=1, corner=2, screw=3, post_d=4, post_h=5, notch_w=10, notch_depth=15
):
    case = s3d.extrude(name, s3d.rect(w, d, r=corner), h, both=True)
    cavity = s3d.at(s3d.extrude("cavity", cavity_outline(w, d, t, corner), h - t), z=-h / 2 + t)
    case = s3d.cut(case, cavity)
    s3d.hole(case, screw, on=s3d.grid(2, 1, w - 7).move(y=-d / 2 + 3.5))
    s3d.hole(case, screw, on=(0, d / 2 - 3.5))
    case = floor_post(case, -14.5, 14.5, post_d, post_h, t, h)
    case = floor_post(case, 19.5, -19.5, post_d, post_h, t, h)
    notch = s3d.at(
        s3d.box("rim_notch", notch_w, t * 3, notch_depth), x=-1.5, y=-d / 2, z=h / 2 - notch_depth
    )
    side = s3d.at(s3d.box("side_window", t * 3, 9, 7), x=w / 2, y=17, z=-7.5)
    end = s3d.at(s3d.box("end_window", 16, t * 3, 3), x=-17, y=d / 2, z=-2.5)
    return s3d.cut(case, notch, side, end)


def floor_post(case, x, y, diameter, height, t, h):
    post = s3d.at(s3d.cylinder("floor_post", diameter, height), x=x, y=y, z=-h / 2 + t)
    case = s3d.join(case, post)
    s3d.hole(case, diameter / 2, on=(x, y))
    return case


def cavity_outline(w, d, t, r):
    x = w / 2 - t
    y = d / 2 - t
    a = x - r
    b = y - r
    return s3d.poly(
        [
            (-x, b),
            s3d.arc(center=(-a, b), r=r, start=180, end=90),
            (-4.5, y),
            s3d.arc(center=(-4.5, b), r=r, start=90, end=0),
            (-2.5, 27.5),
            s3d.arc(center=(-0.5, 27.5), r=r, start=180, end=270),
            (0.5, 25.5),
            s3d.arc(center=(0.5, 27.5), r=r, start=270, end=360),
            (2.5, b),
            s3d.arc(center=(4.5, b), r=r, start=180, end=90),
            (a, y),
            s3d.arc(center=(a, b), r=r, start=90, end=0),
            (x, -23.5),
            s3d.arc(center=(a, -23.5), r=r, start=0, end=-90),
            (22.5, -25.5),
            s3d.arc(center=(22.5, -27.5), r=r, start=90, end=180),
            (20.5, -b),
            s3d.arc(center=(18.5, -b), r=r, start=0, end=-90),
            (-18.5, -y),
            s3d.arc(center=(-18.5, -b), r=r, start=270, end=180),
            (-20.5, -27.5),
            s3d.arc(center=(-22.5, -27.5), r=r, start=0, end=90),
            (-a, -25.5),
            s3d.arc(center=(-a, -23.5), r=r, start=270, end=180),
        ]
    )
