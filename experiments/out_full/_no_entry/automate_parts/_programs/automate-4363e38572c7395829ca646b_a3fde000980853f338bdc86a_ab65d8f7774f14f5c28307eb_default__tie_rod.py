import math

import sand3d as s3d


def tie_rod_alone():
    b0 = tie_rod_body()
    return s3d.assembly("tie_rod_alone", b0)


def tie_rod_body():
    return s3d.group(
        "tie_rod_body",
        s3d.transform(tie_rod("tie_rod"), x=0, y=0, z=3, rx=0, ry=0, rz=0),
    )


def tie_rod(
    name,
    length=144.2,
    width=17.2,
    thickness=6,
    eye_d=14.2,
    bore_d=10.2,
    pin_d=3.1,
    tab_outer=15.5,
    tab_inner=6,
    pin_pitch=22,
    notch_y=-4.52,
    bar_bottom=-3.6,
    step_y=-0.6,
    shoulder=22.5,
):
    eye_x = (length - eye_d) / 2
    eye_y = (width - eye_d) / 2
    low = -width / 2
    outline = s3d.poly(
        [
            (0, low),
            (shoulder, low),
            (shoulder + bar_bottom - low, bar_bottom),
            (eye_x, bar_bottom),
            (eye_x, eye_y),
            (tab_outer, eye_y),
            (tab_outer, step_y),
            (tab_inner, step_y),
            (tab_inner, notch_y),
            (0, notch_y),
        ]
    )
    half = s3d.extrude(name, outline, thickness, both=True)
    eye = s3d.at(s3d.extrude("eye", s3d.circle(eye_d), thickness, both=True), x=eye_x, y=eye_y)
    half = s3d.join(half, eye)
    rod = s3d.join(half, s3d.transform(s3d.copy(half), mirror="x"))
    rod = eye_bores(rod, bore_d, eye_x, eye_y)
    return pin_bores(rod, pin_d, pin_pitch, step_y, step_y - low)


def eye_bores(rod, diameter, spacing, y):
    return s3d.hole(rod, diameter, on=s3d.grid(2, 1, 2 * spacing).move(y=y))


def pin_bores(rod, diameter, pitch, y, depth):
    frames = s3d.grid(2, 1, pitch, on=s3d.Frame((0, y, 0), normal=(0, 1, 0)))
    return s3d.hole(rod, diameter, on=frames, depth=depth)
