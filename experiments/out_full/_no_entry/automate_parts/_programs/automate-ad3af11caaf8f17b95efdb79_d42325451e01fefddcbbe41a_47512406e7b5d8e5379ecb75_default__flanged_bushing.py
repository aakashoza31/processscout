import math

import sand3d as s3d


def flanged_bushing_alone():
    b0 = flanged_bushing_body()
    return s3d.assembly("flanged_bushing_alone", b0)


def flanged_bushing_body():
    return s3d.group(
        "flanged_bushing_body",
        s3d.transform(flanged_bushing("flanged_bushing"), x=0, y=0, z=15.88, rx=0, ry=0, rz=0),
    )


def flanged_bushing(
    name,
    length=13.82,
    outer_d=31.75,
    flange_l=5.21,
    stem_d=12.45,
    stem_l=2.92,
    bore_d=9.55,
    counter_d=18.16,
    counter_l=3.47,
):
    low = -length / 2
    high = length / 2
    outline = s3d.poly(
        [
            (0, low),
            (stem_d / 2, low),
            (stem_d / 2, low + stem_l),
            (outer_d / 2, high - flange_l),
            (outer_d / 2, high),
            (0, high),
        ]
    )
    part = s3d.revolve(name, outline)
    part = stepped_bore(part, bore_d, counter_d, counter_l)
    return s3d.at(part, ry=90)


def stepped_bore(part, bore_d, counter_d, counter_l):
    return s3d.hole(part, bore_d, on=s3d.bbox(part, "+Z"), cbore=(counter_d, counter_l))
