import math

import sand3d as s3d


def clamp_bracket_alone():
    b0 = clamp_bracket_body()
    return s3d.assembly("clamp_bracket_alone", b0)


def clamp_bracket_body():
    return s3d.group(
        "clamp_bracket_body",
        s3d.transform(clamp_bracket("clamp_bracket"), x=0, y=0, z=72.72, rx=0, ry=0, rz=0),
    )


def clamp_bracket(name, w=105.02, d=25.4, h=145.45):
    half_w = w / 2
    half_h = h / 2
    leg_inner = -18.53
    profile = s3d.poly(
        [
            (-half_w, -19.98),
            (-half_w, 42.73),
            (half_w, 42.73),
            (half_w, -19.98),
            (leg_inner, -19.98),
            (leg_inner, -half_h),
            (-half_w, -half_h),
        ],
        fillet=2.54,
    )
    body = s3d.at(s3d.extrude(name, profile, d, both=True), rx=90)
    post = s3d.at(s3d.cylinder("post", 17.03, 30), x=-29.07, y=1.52, z=42.73)
    s3d.join(body, post)
    return body
