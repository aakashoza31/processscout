import math

import sand3d as s3d


def sliding_jaw_alone():
    b0 = sliding_jaw_body()
    return s3d.assembly("sliding_jaw_alone", b0)


def sliding_jaw_body():
    return s3d.group(
        "sliding_jaw_body",
        s3d.transform(sliding_jaw("sliding_jaw"), x=0, y=0, z=7.5, rx=0, ry=0, rz=0),
    )


def sliding_jaw(
    name, w=60, d=30, h=15, bore=24, cross=5, counter=10, bore_y=-7, groove=10, recess=2
):
    body = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    s3d.hole(body, bore, on=(0, bore_y))
    cross_bore(body, d, cross, counter, recess)
    side_grooves(body, w, d, h, groove)
    return body


def cross_bore(body, depth, diameter, counter, recess):
    face = s3d.Frame((0, depth / 2, 0), normal=(0, 1, 0), up=(0, 0, 1))
    s3d.hole(body, diameter, on=face, cbore=(counter, recess))


def side_grooves(body, width, depth, height, groove):
    tool = s3d.extrude("groove", s3d.rect(groove, depth), height / 3, both=True)
    tool = s3d.at(tool, x=(width - groove) / 2)
    other = s3d.transform(s3d.copy(tool), mirror="x")
    s3d.cut(body, tool, other)
