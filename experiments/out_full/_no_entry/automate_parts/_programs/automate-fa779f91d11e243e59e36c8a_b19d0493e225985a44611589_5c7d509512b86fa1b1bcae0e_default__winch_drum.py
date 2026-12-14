import math

import sand3d as s3d


def winch_drum_alone():
    b0 = winch_drum_body()
    return s3d.assembly("winch_drum_alone", b0)


def winch_drum_body():
    return s3d.group(
        "winch_drum_body",
        s3d.transform(winch_drum("winch_drum"), x=0, y=0, z=50, rx=0, ry=0, rz=0),
    )


def winch_drum(name, outer_d=100, length=40, bore_d=80, shoulder_d=84, shoulder_depth=1.5):
    middle_len = length - 2 * shoulder_depth
    middle = s3d.at(s3d.tube(name, outer_d, bore_d, middle_len), rx=90, y=middle_len / 2)
    end_section = s3d.tube("end_section", outer_d, shoulder_d, shoulder_depth)
    low = s3d.at(s3d.copy(end_section), rx=90, y=length / 2)
    high = s3d.at(end_section, rx=90, y=-length / 2 + shoulder_depth)
    return s3d.join(middle, low, high)
