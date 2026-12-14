import math
import sand3d as s3d


def sliding_collar_rod():
    stationary_rod = stationary_rod_body()
    moving_collar = sliding_collar(stationary_rod, "moving_collar", x=-21.63, z=4.81, ry=-90)
    return s3d.assembly("sliding_collar_rod", stationary_rod, moving_collar)


def sliding_collar(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    collar = s3d.at(moving_collar_body(name), on=frame)
    s3d.joint(f"{name}_slide", collar, frame, kind="prismatic", range=(-56.1, 9.6))
    return collar


def stationary_rod_body():
    guide_rod_piece = s3d.transform(guide_rod("guide_rod_piece"), x=0.02, y=0, z=4.81, rx=0, ry=0, rz=0)
    return s3d.group("stationary_rod", guide_rod_piece)


def moving_collar_body(name):
    piece = s3d.transform(collar(f"{name}_piece"), x=0, y=0, z=1.59, rx=0, ry=90, rz=0)
    return s3d.group(name, piece)


def guide_rod(name, length=68.83, diameter=6.35, bore_d=3.53, bore_l=19.05):
    shaft_len = 66.9
    ball_d = 7.14
    tip_len = bore_d / 2 / math.tan(math.radians(72.21))
    flare_len = (diameter - bore_d) / 2 / math.tan(math.radians(85.18))
    shaft = s3d.at(s3d.cylinder("shaft", diameter, shaft_len), ry=90, x=0.97 - shaft_len / 2)
    ball = s3d.at(s3d.sphere("ball", ball_d), x=-30.85, z=-ball_d / 2)
    cone_a = s3d.at(s3d.cone("tip", bore_d, tip_len), ry=90, x=14.96 - tip_len / 2)
    cone_b = s3d.at(s3d.cone("flare", diameter, flare_len, d2=bore_d), ry=90, x=34.36 - flare_len / 2)
    body = s3d.join(shaft, ball, cone_a, cone_b)
    s3d.hole(body, bore_d, depth=bore_l, on=s3d.Frame((24.77, 0, 0), normal=(1, 0, 0)))
    return body


def collar(name):
    ob = s3d.extrude(name, s3d.circle(9.53), 3.18, both=True)
    s3d.hole(ob, 6.35)
    return s3d.at(ob, ry=90)
