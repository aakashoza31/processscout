import math

import sand3d as s3d


def feed_roller_alone():
    b0 = feed_roller_body()
    return s3d.assembly("feed_roller_alone", b0)


def feed_roller_body():
    return s3d.group(
        "feed_roller_body",
        s3d.transform(feed_roller("feed_roller"), x=0, y=0, z=31.75, rx=0, ry=0, rz=0),
    )


def feed_roller(name, bore_d=19.05, shaft_d=31.75, shaft_len=12.7, roller_d=63.5, roller_len=49.21):
    body = s3d.at(s3d.extrude(name, s3d.circle(roller_d), roller_len, both=True), rx=90, y=6.35)
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), shaft_len, both=True), rx=90, y=-24.61)
    s3d.join(body, shaft)
    bore_frame = s3d.Frame((0, 30.955, 0), normal=(0, -1, 0))
    s3d.hole(body, bore_d, on=bore_frame)
    return body
