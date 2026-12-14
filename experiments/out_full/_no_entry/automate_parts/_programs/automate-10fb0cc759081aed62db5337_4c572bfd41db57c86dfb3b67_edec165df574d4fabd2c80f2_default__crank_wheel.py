import math

import sand3d as s3d


def crank_wheel_alone():
    b0 = crank_wheel_body()
    return s3d.assembly("crank_wheel_alone", b0)


def crank_wheel_body():
    return s3d.group(
        "crank_wheel_body",
        s3d.transform(crank_wheel("crank_wheel"), x=0, y=0, z=22.23, rx=0, ry=0, rz=0),
    )


def crank_wheel(name, d=44.45, width=38.1, bore_d=9.53):
    small_d = d * 25.4 / 44.45
    mid_d = d * 34.92 / 44.45
    short_len = width / 3
    mid_len = width * 9.52 / 38.1
    long_len = width * 15.88 / 38.1
    large = s3d.at(s3d.extrude("large", s3d.circle(d), long_len, both=True), rx=90, y=11.11)
    middle = s3d.at(s3d.extrude("middle", s3d.circle(mid_d), mid_len, both=True), rx=90, y=-1.59)
    small = s3d.at(s3d.extrude("small", s3d.circle(small_d), short_len, both=True), rx=90, y=-12.7)
    wheel = s3d.join(large, middle, small)
    drill_depth = width / 3
    bore = s3d.at(
        s3d.extrude("bore", s3d.circle(bore_d), drill_depth, both=True), rx=90, y=12.7, z=12.7
    )
    point_len = (bore_d / 2) / math.tan(math.radians(59))
    point = s3d.at(s3d.cone("point", bore_d, point_len), rx=90, y=4.92, z=12.7)
    wheel = s3d.cut(wheel, bore, point)
    return wheel
