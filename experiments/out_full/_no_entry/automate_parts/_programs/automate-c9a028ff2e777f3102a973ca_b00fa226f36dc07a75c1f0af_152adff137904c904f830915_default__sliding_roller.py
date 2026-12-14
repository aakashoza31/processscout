import math

import sand3d as s3d


def sliding_roller_alone():
    b0 = sliding_roller_body()
    return s3d.assembly("sliding_roller_alone", b0)


def sliding_roller_body():
    return s3d.group(
        "sliding_roller_body",
        s3d.transform(sliding_roller("sliding_roller"), x=0, y=0, z=13.71, rx=0, ry=0, rz=0),
    )


def sliding_roller(name, body_d=27.43, body_len=6.35, nose_d=15.88, nose_len=3.18, bore_d=6.35):
    start_x = -(body_len + nose_len) / 2
    nose_x = (body_len - nose_len) / 2
    total_len = body_len + nose_len
    body = s3d.at(s3d.cylinder("body", body_d, body_len), x=start_x, ry=90)
    nose = s3d.at(s3d.cylinder("nose", nose_d, nose_len), x=nose_x, ry=90)
    roller = s3d.join(body, nose)
    bore = s3d.at(s3d.cylinder("bore_tool", bore_d, total_len), x=start_x, ry=90)
    return s3d.cut(roller, bore)
