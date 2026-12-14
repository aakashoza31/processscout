import math

import sand3d as s3d


def nylon_bearing_sleeve_alone():
    b0 = nylon_bearing_sleeve_body()
    return s3d.assembly("nylon_bearing_sleeve_alone", b0)


def nylon_bearing_sleeve_body():
    return s3d.group(
        "nylon_bearing_sleeve_body",
        s3d.transform(
            nylon_bearing_sleeve("nylon_bearing_sleeve"), x=0, y=0, z=9.53, rx=0, ry=0, rz=0
        ),
    )


def nylon_bearing_sleeve(
    name, length=65.68, outer_d=19.05, bore_d=6.35, land_d=17.5, land_len=1.09
):
    core_len = length - 2 * land_len
    core = s3d.extrude(name, s3d.circle(outer_d), core_len, both=True)
    end = s3d.at(
        s3d.extrude("end_land", s3d.circle(land_d), land_len, both=True),
        z=length / 2 - land_len / 2,
    )
    other_end = s3d.transform(s3d.copy(end), mirror="z")
    s3d.join(core, end, other_end)
    s3d.hole(core, bore_d)
    return s3d.at(core, rx=90)
