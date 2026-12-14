import math

import sand3d as s3d


def pivot_bracket_alone():
    b0 = pivot_bracket_body()
    return s3d.assembly("pivot_bracket_alone", b0)


def pivot_bracket_body():
    return s3d.group(
        "pivot_bracket_body",
        s3d.transform(pivot_bracket("pivot_bracket"), x=0, y=0, z=35, rx=0, ry=0, rz=0),
    )


def pivot_bracket(
    name,
    length=185,
    width=75,
    height=70,
    base_length=100,
    base_t=15,
    web_t=25,
    cheek_t=7.5,
    eye_d=60,
    eye_h=20,
    bore_d=35,
    pivot_d=40,
    cheek_d=70,
):
    left = -length / 2
    foot = left + base_length
    bottom = -height / 2
    pivot_x = foot + pivot_d / 2
    pivot_z = bottom + base_t + bore_d / 2
    eye_x = length / 2 - eye_d / 2
    top = height / 2
    base = s3d.at(
        s3d.extrude(name, s3d.rect(base_length, width), base_t, both=True),
        x=left + base_length / 2,
        z=bottom + base_t / 2,
    )
    outline = s3d.poly(
        [
            (left, bottom + base_t),
            s3d.spline(
                [
                    (left, bottom + base_t),
                    (left + base_length / 8, 2),
                    (left + base_length / 2, 23),
                    (eye_x - eye_d / 2, top),
                ],
                tangents=((0, 1), (1, 0)),
            ),
            (eye_x, top),
            (eye_x, top - eye_h),
            (eye_x - eye_d / 2, top - eye_h),
            (eye_x - eye_d / 2, pivot_z + pivot_d / 2),
            (pivot_x, pivot_z + pivot_d / 2),
            s3d.arc(center=(pivot_x, pivot_z), r=pivot_d / 2, start=90, end=180),
            (foot, bottom + base_t),
        ]
    )
    web = s3d.at(s3d.extrude("web", outline, web_t, both=True), rx=90)
    cheek_profile = s3d.poly(
        [
            (pivot_x - cheek_d / 2, bottom + base_t),
            (pivot_x - cheek_d / 2, pivot_z),
            s3d.arc(center=(pivot_x, pivot_z), r=cheek_d / 2, start=180, end=100),
            (eye_x - bore_d / 2, top - base_t / 5),
            (eye_x - bore_d / 2, pivot_z + pivot_d / 2),
            (pivot_x, pivot_z + pivot_d / 2),
            s3d.arc(center=(pivot_x, pivot_z), r=pivot_d / 2, start=90, end=180),
            (foot, bottom + base_t),
        ]
    )
    cheek = s3d.at(
        s3d.extrude("cheek", cheek_profile, cheek_t, both=True), rx=90, y=(web_t + cheek_t) / 2
    )
    twin = s3d.transform(s3d.copy(cheek), mirror="y")
    eye = s3d.at(
        s3d.extrude("eye", s3d.circle(eye_d), eye_h, both=True), x=eye_x, z=top - eye_h / 2
    )
    result = s3d.join(base, web, cheek, twin, eye)
    return eye_bore(result, bore_d, eye_x, top)


def eye_bore(ob, diameter, x, z):
    return s3d.hole(ob, diameter, on=s3d.Frame((x, 0, z)))
