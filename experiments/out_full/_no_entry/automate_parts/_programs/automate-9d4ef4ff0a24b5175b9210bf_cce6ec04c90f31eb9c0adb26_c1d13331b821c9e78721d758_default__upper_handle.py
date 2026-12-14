import math

import sand3d as s3d


def upper_handle_alone():
    b0 = upper_handle_body()
    return s3d.assembly("upper_handle_alone", b0)


def upper_handle_body():
    return s3d.group(
        "upper_handle_body",
        s3d.transform(upper_handle("upper_handle"), x=0, y=0, z=15.53, rx=0, ry=0, rz=0),
    )


def upper_handle(name, w=115.67, t=5, h=31.05, bore_d=4, rim=5):
    handle = handle_blank(name, w, h, t, rim)
    handle = s3d.at(handle, rx=90, y=0.73)
    handle = s3d.transform(handle, mirror="y")
    s3d.hole(handle, bore_d, on=s3d.Frame((44.3, 4.27, -0.01), normal=(0, 1, 0)))
    return handle


def handle_blank(name, w, h, t, rim):
    top = h / 2 - 1
    outline = s3d.poly(
        [
            (-52.7, top),
            (44.3, top),
            s3d.arc(center=(44.3, 1.99), r=12.5, start=90, end=0),
            (56.8, -2.01),
            s3d.arc(center=(44.3, -2.01), r=12.5, start=0, end=-80),
            s3d.spline(
                [
                    (46.47, -14.32),
                    (42, -10.5),
                    (35, -7.5),
                    (29, -6.4),
                    (22, -7.4),
                    (15, -10.5),
                    (11, -10.7),
                    (-5, -7.3),
                    (-24, -4.7),
                    (-43, -4.0),
                    (-51.64, -5.1),
                ]
            ),
            s3d.arc(center=(-51.64, -0.1), r=rim, start=-90, end=-174),
            (-57.7, 8.99),
            s3d.arc(center=(-52.7, 9.49), r=rim, start=180, end=90),
        ]
    )
    return s3d.extrude(name, outline, t, taper=25)
