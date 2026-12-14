import math

import sand3d as s3d


def cable_drum_alone():
    b0 = cable_drum_body()
    return s3d.assembly("cable_drum_alone", b0)


def cable_drum_body():
    return s3d.group(
        "cable_drum_body",
        s3d.transform(cable_drum("cable_drum"), x=0, y=0, z=47.62, rx=0, ry=0, rz=0),
    )


def cable_drum(name, diameter=95.25, length=76.2, bore_d=88.9, bore_length=74.93):
    drum = s3d.at(s3d.cylinder(name, diameter, length), rx=90, y=length / 2)
    s3d.hole(drum, bore_d, on=s3d.bbox(drum, "-Y"), depth=bore_length)
    return drum
