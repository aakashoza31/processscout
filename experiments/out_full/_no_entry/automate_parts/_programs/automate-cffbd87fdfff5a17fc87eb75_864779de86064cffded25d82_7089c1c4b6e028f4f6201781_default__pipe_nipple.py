import math

import sand3d as s3d


def pipe_nipple_alone():
    b0 = pipe_nipple_body()
    return s3d.assembly("pipe_nipple_alone", b0)


def pipe_nipple_body():
    return s3d.group(
        "pipe_nipple_body",
        s3d.transform(pipe_nipple("pipe_nipple"), x=0, y=0, z=89.53, rx=0, ry=0, rz=0),
    )


def pipe_nipple(name, length=179.06, outer_d=17.14, bore_d=12.52):
    body_len = length - 2 * 15.885
    core = s3d.extrude(name, s3d.circle(outer_d), body_len, both=True)
    core = s3d.at(core, y=0.04)
    end_d = 16.26
    tip_d = 14.01
    lead_len = (end_d - tip_d) / (2 * math.tan(math.radians(46.78)))
    taper_len = (17.15 - 16.26) / (2 * math.tan(math.radians(1.78)))
    collar_len = 15.885 - lead_len
    end_a = s3d.extrude("end", s3d.circle(end_d), collar_len, both=True)
    end_a = s3d.at(end_a, y=0.04, z=length / 2 - collar_len / 2)
    end_b = s3d.transform(s3d.copy(end_a), mirror="z")
    shaft = s3d.join(core, end_a, end_b)
    shaft = s3d.hole(shaft, bore_d)
    return shaft
