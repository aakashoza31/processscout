import math

import sand3d as s3d


def retaining_washer_alone():
    b0 = retaining_washer_body()
    return s3d.assembly("retaining_washer_alone", b0)


def retaining_washer_body():
    return s3d.group(
        "retaining_washer_body",
        s3d.transform(retaining_washer("retaining_washer"), x=0, y=0, z=3, rx=0, ry=0, rz=0),
    )


def retaining_washer(name, outer_d=81.2, bore_d=29, inner_d=72.64, shoulder_d=77.26):
    lower = s3d.at(s3d.tube("lower", shoulder_d, inner_d, 5), z=-3)
    upper = s3d.at(s3d.tube("upper", outer_d, bore_d, 1), z=2)
    s3d.join(lower, upper)
    return lower
