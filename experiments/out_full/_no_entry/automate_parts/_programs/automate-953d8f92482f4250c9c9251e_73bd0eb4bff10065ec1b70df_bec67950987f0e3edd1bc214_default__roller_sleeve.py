import math

import sand3d as s3d


def roller_sleeve_alone():
    b0 = roller_sleeve_body()
    return s3d.assembly("roller_sleeve_alone", b0)


def roller_sleeve_body():
    return s3d.group(
        "roller_sleeve_body",
        s3d.transform(roller_sleeve("roller_sleeve"), x=0, y=0, z=19.05, rx=0, ry=0, rz=0),
    )


def roller_sleeve(
    name,
    outer_d=38.09,
    body_len=93.18,
    bore_d=14,
    inner_len=88.3,
    neck_d=20.02,
    neck_len=10.07,
    end_d=18,
    end_len=5.6,
):
    body = s3d.extrude(name, s3d.circle(outer_d), body_len, both=True)
    body = s3d.at(body, rx=90, y=-2.24)
    bore = s3d.extrude("bore", s3d.circle(bore_d), inner_len, both=True)
    bore = s3d.at(bore, rx=90, y=10.27)
    s3d.cut(body, bore)
    neck = s3d.extrude("neck", s3d.circle(neck_d), neck_len, both=True)
    neck = s3d.at(neck, rx=90, y=49.39)
    end = s3d.extrude("end", s3d.circle(end_d), end_len, both=True)
    end = s3d.at(end, rx=90, y=-51.63)
    mid = s3d.extrude("mid", s3d.circle(end_d), end_len, both=True)
    mid = s3d.at(mid, rx=90)
    s3d.join(body, neck, end, mid)
    return body
