import sand3d as s3d
import math


def rotating_clamp():
    fixed_bracket = fixed_bracket_body()
    rotating_bracket = bracket(fixed_bracket, "rotating_bracket", x=-29.11, y=0.02, z=130.44)
    return s3d.assembly("rotating_clamp", fixed_bracket, rotating_bracket)


def bracket(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_bracket = s3d.at(rotating_bracket_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_bracket, frame, kind="continuous")
    return rotating_bracket


def fixed_bracket_body():
    clamp_bracket_1 = clamp_bracket("clamp_bracket_1")
    clamp_bracket_1 = s3d.transform(clamp_bracket_1, x=-0.04, y=1.55, z=203.16, rx=180, ry=0, rz=0)
    return s3d.group("fixed_bracket", clamp_bracket_1)


def rotating_bracket_body(name):
    piece = clamp_bracket(f"{name}_piece")
    piece = s3d.transform(piece, x=29.07, y=-1.52, z=-57.73, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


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
