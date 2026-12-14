import math

import sand3d as s3d


def glasses_front_alone():
    b0 = glasses_front_body()
    return s3d.assembly("glasses_front_alone", b0)


def glasses_front_body():
    return s3d.group(
        "glasses_front_body",
        s3d.transform(glasses_front("glasses_front"), x=0, y=0, z=8.95, rx=0, ry=0, rz=0),
    )


def glasses_front(name, w=148.07, d=40.86, h=17.89, rim=3, hinge_d=3.96, bore_d=1.75):
    frame = rim_half(name, w, d, rim)
    s3d.join(frame, s3d.transform(s3d.copy(frame), mirror="x"))
    add_hinge(frame, w, hinge_d, bore_d)
    return frame


def rim_half(name, w, d, rim):
    # Measured silhouette stations of the left lens and half bridge.
    outline = s3d.poly(
        [
            (0, 14),
            s3d.spline([(0, 14), (-16, 18), (-35, d / 2), (-54, 18), (-w / 2, 12)]),
            (-w / 2, 3),
            (-68, 3),
            s3d.spline(
                [
                    (-68, 3),
                    (-64, -9),
                    (-58, -18),
                    (-45, -d / 2),
                    (-25, -19),
                    (-14, -14),
                    (-10, -4),
                    (-6, 8),
                    (0, 10),
                ]
            ),
        ]
    )
    part = s3d.extrude(name, outline, rim, both=True)
    # The lens aperture follows the rounded rectangular optical outline.
    aperture = s3d.spline(
        [
            (-65, 10),
            (-56, 15),
            (-36, 18),
            (-19, 16),
            (-10, 10),
            (-10, 3),
            (-14, -11),
            (-20, -16),
            (-36, -18),
            (-52, -18),
            (-59, -14),
            (-63, -4),
        ],
        closed=True,
    )
    s3d.pocket(part, aperture)
    return part


def add_hinge(part, w, diameter, bore):
    tab = s3d.at(s3d.extrude("hinge foot", s3d.rect(6, 9), 1), x=w / 2 - 3, y=7.2, z=0.5)
    lug = s3d.at(
        s3d.extrude("hinge lug", s3d.circle(diameter), 4, both=True), x=71.04, y=7.2, z=6.75, rx=90
    )
    web = s3d.at(s3d.box("hinge web", diameter, 4, 5.25), x=71.04, y=7.2, z=1.5)
    s3d.join(tab, lug, web)
    s3d.hole(tab, bore, on=s3d.Frame((71.04, 9.2, 6.75), normal=(0, 1, 0)))
    s3d.join(part, tab, s3d.transform(s3d.copy(tab), mirror="x"))
