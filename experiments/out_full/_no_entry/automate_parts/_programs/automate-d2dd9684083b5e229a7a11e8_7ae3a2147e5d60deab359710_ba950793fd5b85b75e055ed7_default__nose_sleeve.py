import math

import sand3d as s3d


def nose_sleeve_alone():
    b0 = nose_sleeve_body()
    return s3d.assembly("nose_sleeve_alone", b0)


def nose_sleeve_body():
    return s3d.group(
        "nose_sleeve_body",
        s3d.transform(nose_sleeve("nose_sleeve"), x=0, y=0, z=43, rx=0, ry=0, rz=0),
    )


def nose_sleeve(name, length=86, outer_d=9.5, upper_d=8.5):
    middle_len = 39.8
    upper_len = 30.2
    tip_len = length - middle_len - upper_len
    lower = s3d.at(s3d.cone("lower", outer_d, tip_len, d2=2.2), z=0)
    body = s3d.at(s3d.cylinder("body", outer_d, middle_len), z=tip_len)
    top = s3d.at(s3d.cylinder("top", upper_d, upper_len), z=tip_len + middle_len)
    part = s3d.join(lower, body, top)
    lower_bore = s3d.at(s3d.cylinder("lower_bore", 8.5, middle_len), z=tip_len)
    upper_bore = s3d.at(s3d.cylinder("upper_bore", 8, upper_len), z=tip_len + middle_len)
    s3d.cut(part, lower_bore, upper_bore)
    return s3d.at(part, z=-43)
