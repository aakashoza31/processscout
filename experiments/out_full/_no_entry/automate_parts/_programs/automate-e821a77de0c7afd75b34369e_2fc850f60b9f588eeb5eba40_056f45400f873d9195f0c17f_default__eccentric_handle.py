import math

import sand3d as s3d


def eccentric_handle_alone():
    b0 = eccentric_handle_body()
    return s3d.assembly("eccentric_handle_alone", b0)


def eccentric_handle_body():
    return s3d.group(
        "eccentric_handle_body",
        s3d.transform(eccentric_handle("eccentric_handle"), x=0, y=0, z=9.05, rx=0, ry=0, rz=0),
    )


def eccentric_handle(
    name,
    w=59.05,
    d=13.5,
    h=18,
    eye_x=-22.78,
    eye_d=13.5,
    bore_d=8.1,
    fork_end=-16.58,
    cheek=3.8,
    fork_h=13,
):
    outline = s3d.poly(
        [
            (eye_x, -eye_d / 2),
            s3d.arc(center=(eye_x, 0), r=eye_d / 2, start=270, end=90),
            s3d.spline(
                [
                    (eye_x, eye_d / 2),
                    (-16, 4.5),
                    (-10, 4.1),
                    (-4, 5),
                    (4, 6.4),
                    (12, 6.5),
                    (20, 5.5),
                    (27.8, 3.7),
                ]
            ),
            s3d.arc(center=(27.8, 2), r=1.7, start=90, end=-90),
            s3d.spline(
                [
                    (27.8, 0.3),
                    (20, 2),
                    (12, 2.7),
                    (4, 2.4),
                    (-4, 0.5),
                    (-12, -1),
                    (-17, -3.6),
                    (eye_x, -eye_d / 2),
                ]
            ),
        ]
    )
    grip = s3d.extrude(name, outline, h, both=True)
    grip = height_envelope(grip, w, h, fork_h)
    grip = fork_detail(grip, eye_x, bore_d, fork_end, fork_h, cheek, d, w)
    return grip


def height_envelope(ob, w, h, fork_h):
    profile = s3d.poly(
        [
            (-w / 2, -fork_h / 2),
            (-6, -fork_h / 2),
            s3d.spline(
                [
                    (-6, -fork_h / 2),
                    (0, -7),
                    (8, -h / 2),
                    (19, -h / 2),
                    (25, -7.8),
                    (w / 2, 0),
                    (25, 7.8),
                    (19, h / 2),
                    (8, h / 2),
                    (0, 7),
                    (-6, fork_h / 2),
                ]
            ),
            (-w / 2, fork_h / 2),
        ]
    )
    tool = s3d.extrude("height", profile, w, both=True)
    tool = s3d.at(tool, rx=90)
    return s3d.intersect(ob, tool)


def fork_detail(ob, eye_x, bore_d, fork_end, fork_h, cheek, d, w):
    gap = fork_h - 2 * cheek
    tool = s3d.extrude("fork opening", s3d.rect(w, d * 2), gap, both=True)
    tool = s3d.at(tool, x=fork_end - w / 2)
    ob = s3d.cut(ob, tool)
    return s3d.hole(ob, bore_d, on=(eye_x, 1))
