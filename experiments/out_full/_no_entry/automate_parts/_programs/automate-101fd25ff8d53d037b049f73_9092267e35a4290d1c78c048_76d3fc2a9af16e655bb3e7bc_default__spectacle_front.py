import math

import sand3d as s3d


def spectacle_front_alone():
    b0 = spectacle_front_body()
    return s3d.assembly("spectacle_front_alone", b0)


def spectacle_front_body():
    return s3d.group(
        "spectacle_front_body",
        s3d.transform(spectacle_front("spectacle_front"), x=0, y=0, z=8.95, rx=0, ry=0, rz=0),
    )


def spectacle_front(
    name, width=148.07, depth=40.86, height=17.89, rim_t=2.5, hinge_d=3.96, pin_d=1.75
):
    half = rim_half(name, width / 2 - 1.1, depth / 2, rim_t)
    pad = nose_pad(rim_t, hinge_d)
    half = s3d.join(half, pad)
    twin = s3d.transform(s3d.copy(half), mirror="x")
    front = s3d.join(half, twin)
    lug = hinge(hinge_d, pin_d, height / 2, width / 2 - 3, 7.2)
    other = s3d.transform(s3d.copy(lug), mirror="x")
    return s3d.join(front, lug, other)


def rim_half(name, w, d, t):
    outline = s3d.poly(
        [
            (0, 14),
            s3d.spline(
                [
                    (0, 14),
                    (20, d - 1.1),
                    (45, 19),
                    (w, 12),
                    (w, 4),
                    (63, -9),
                    (59, -18),
                    (40, -20),
                    (18, -17),
                    (11, -10),
                    (7, 7),
                    (0, 10),
                ]
            ),
            (0, 14),
        ]
    )
    rim = s3d.at(s3d.extrude(name, outline, t), z=-t / 2)
    lens = s3d.spline(
        [
            (10, 9),
            (19, 16),
            (36, 17),
            (54, 14),
            (64, 8),
            (62, -5),
            (57, -15),
            (43, -18),
            (25, -17),
            (15, -12),
        ],
        closed=True,
    )
    return s3d.pocket(rim, lens)


def nose_pad(t, d):
    return s3d.loft(
        "nose support",
        s3d.station(t / 2, d, 17, x=10, y=0),
        s3d.station(t / 2 + d, d / 2, 11, x=9, y=2),
    )


def hinge(d, bore, h, x, y):
    base = s3d.at(s3d.box("hinge base", d, 4, h - d / 2), x=x, y=y, z=-1.24)
    barrel = s3d.at(s3d.extrude("barrel", s3d.circle(d), 4, both=True), rx=90, x=x, y=y, z=6.75)
    lug = s3d.join(base, barrel)
    return s3d.hole(lug, bore, on=s3d.Frame((x, y - 2, 6.75), normal=(0, -1, 0)))
