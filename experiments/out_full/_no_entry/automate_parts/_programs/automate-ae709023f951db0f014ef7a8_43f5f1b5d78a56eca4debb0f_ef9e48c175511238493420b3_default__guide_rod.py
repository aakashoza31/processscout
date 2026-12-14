import math

import sand3d as s3d


def guide_rod_alone():
    b0 = guide_rod_body()
    return s3d.assembly("guide_rod_alone", b0)


def guide_rod_body():
    return s3d.group(
        "guide_rod_body",
        s3d.transform(guide_rod("guide_rod"), x=0, y=0, z=3.17, rx=0, ry=0, rz=0),
    )


def guide_rod(name, length=68.83, diameter=6.35, bore_d=3.53, bore_l=19.05):
    shaft_len = 66.9
    ball_d = 7.14
    tip_len = bore_d / 2 / math.tan(math.radians(72.21))
    flare_len = (diameter - bore_d) / 2 / math.tan(math.radians(85.18))
    shaft = s3d.at(s3d.cylinder("shaft", diameter, shaft_len), ry=90, x=0.97 - shaft_len / 2)
    ball = s3d.at(s3d.sphere("ball", ball_d), x=-30.85, z=-ball_d / 2)
    cone_a = s3d.at(s3d.cone("tip", bore_d, tip_len), ry=90, x=14.96 - tip_len / 2)
    cone_b = s3d.at(
        s3d.cone("flare", diameter, flare_len, d2=bore_d), ry=90, x=34.36 - flare_len / 2
    )
    body = s3d.join(shaft, ball, cone_a, cone_b)
    s3d.hole(body, bore_d, depth=bore_l, on=s3d.Frame((24.77, 0, 0), normal=(1, 0, 0)))
    return body
