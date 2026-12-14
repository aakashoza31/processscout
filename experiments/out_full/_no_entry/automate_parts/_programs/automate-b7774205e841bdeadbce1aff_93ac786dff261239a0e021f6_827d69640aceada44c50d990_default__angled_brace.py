import math

import sand3d as s3d


def angled_brace_alone():
    b0 = angled_brace_body()
    return s3d.assembly("angled_brace_alone", b0)


def angled_brace_body():
    return s3d.group(
        "angled_brace_body",
        s3d.transform(angled_brace("angled_brace"), x=0, y=0, z=70, rx=0, ry=0, rz=0),
    )


def angled_brace(name, length=1212, width=250, height=140):
    half_length = length / 2
    half_height = height / 2
    left_run = half_height * 0.25 / 0.97
    right_run = half_height * 0.51 / 0.86
    profile = s3d.poly(
        [
            (-half_length, -half_height),
            (-half_length + left_run, half_height),
            (half_length - right_run, half_height),
            (half_length, -half_height),
        ]
    )
    brace = s3d.extrude(name, profile, width, both=True)
    return s3d.at(brace, rx=90)
