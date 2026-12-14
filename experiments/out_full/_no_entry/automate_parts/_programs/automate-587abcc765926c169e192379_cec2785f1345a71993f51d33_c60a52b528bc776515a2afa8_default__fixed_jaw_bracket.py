import math

import sand3d as s3d


def fixed_jaw_bracket_alone():
    b0 = fixed_jaw_bracket_body()
    return s3d.assembly("fixed_jaw_bracket_alone", b0)


def fixed_jaw_bracket_body():
    return s3d.group(
        "fixed_jaw_bracket_body",
        s3d.transform(fixed_jaw_bracket("fixed_jaw_bracket"), x=0, y=0, z=25.4, rx=0, ry=0, rz=0),
    )


def fixed_jaw_bracket(name, w=12.7, length=165.1, height=50.8):
    rail_h = height / 2
    lug_len = height / 2
    bore_small = w / 2
    bore_large = w
    lug_pitch = (length - lug_len) / 2
    body = s3d.at(s3d.extrude(name, s3d.rect(w, length), rail_h), z=-height / 2)
    lug = s3d.at(s3d.extrude("lug", s3d.rect(w, lug_len), rail_h), z=0)
    left = s3d.at(s3d.copy(lug), y=-lug_pitch)
    right = s3d.at(lug, y=lug_pitch)
    s3d.join(body, left, right)
    s3d.hole(body, bore_small, on=s3d.local(body, 0, 69.85, 0, ry=90))
    s3d.hole(body, bore_large, on=s3d.local(body, 0, -69.85, 12.7, ry=90))
    return body
