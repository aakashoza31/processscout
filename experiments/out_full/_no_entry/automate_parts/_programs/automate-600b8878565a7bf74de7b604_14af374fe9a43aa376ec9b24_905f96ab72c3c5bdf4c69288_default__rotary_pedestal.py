import math

import sand3d as s3d


def rotary_pedestal_alone():
    b0 = rotary_pedestal_body()
    return s3d.assembly("rotary_pedestal_alone", b0)


def rotary_pedestal_body():
    return s3d.group(
        "rotary_pedestal_body",
        s3d.transform(rotary_pedestal("rotary_pedestal"), x=0, y=0, z=30, rx=0, ry=0, rz=0),
    )


def rotary_pedestal(name, base_d=100, base_h=30, lug_d=60, lug_length=50, bore_d=10):
    base = s3d.at(s3d.cylinder("base", base_d, base_h), z=-base_h)
    lug_round = s3d.at(s3d.cylinder("lug", lug_d, lug_length), ry=90, x=-lug_length / 2)
    upper = s3d.box("upper", lug_length, lug_d, lug_d / 2)
    lug = s3d.intersect(lug_round, upper)
    s3d.hole(lug, bore_d, on=s3d.Frame((-lug_length / 2, 0, lug_d / 4), normal=(1, 0, 0)))
    s3d.join(base, lug)
    return base
