import math

import sand3d as s3d


def clamp_saddle_alone():
    b0 = clamp_saddle_body()
    return s3d.assembly("clamp_saddle_alone", b0)


def clamp_saddle_body():
    return s3d.group(
        "clamp_saddle_body",
        s3d.transform(clamp_saddle("clamp_saddle"), x=0, y=0, z=32, rx=0, ry=0, rz=0),
    )


def clamp_saddle(name, w=24, d=24, h=64, bore_d=14, pin_d=6.8):
    t = 6
    cheek_y = (d - t) / 2
    pin_z = h / 2 - w / 2
    cheek = s3d.extrude("cheek", s3d.rect(w, h, r=w / 2), t, both=True)
    a = s3d.at(s3d.copy(cheek), y=cheek_y, rx=90)
    b = s3d.at(s3d.copy(cheek), y=-cheek_y, rx=90)
    web = s3d.extrude("web", s3d.rect(w, 2 * cheek_y), 24, both=True)
    body = s3d.join(web, a, b)
    s3d.hole(body, bore_d, on=s3d.Frame((0, 0, 0), normal=(1, 0, 0)))
    fa = s3d.Frame((0, cheek_y, 0), normal=(0, 1, 0))
    fb = s3d.Frame((0, -cheek_y, 0), normal=(0, -1, 0))
    s3d.hole(body, pin_d, on=s3d.grid(1, 2, 0, 2 * pin_z, on=fa))
    s3d.hole(body, pin_d, on=s3d.grid(1, 2, 0, 2 * pin_z, on=fb))
    return body
