import math
import sand3d as s3d


def hinged_pipe_clamp():
    fixed_half = fixed_half_body()
    swinging_half = half(fixed_half, "swinging_half", x=1.09, y=3.98, z=18.38, rx=-90)
    return s3d.assembly("hinged_pipe_clamp", fixed_half, swinging_half)


def half(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    swinging_half = s3d.at(swinging_half_body(name), on=frame)
    s3d.joint(f"{name}_spin", swinging_half, frame, kind="continuous")
    return swinging_half


def fixed_half_body():
    clamp_half_2 = clamp_half("clamp_half_2")
    clamp_half_2 = s3d.transform(clamp_half_2, x=-4.41, y=-0.02, z=12.88)
    return s3d.group("fixed_half", clamp_half_2)


def swinging_half_body(name):
    swinging_half_piece = clamp_half(f"{name}_piece")
    swinging_half_piece = s3d.transform(swinging_half_piece, x=0.29, y=7.77, z=-4, rx=90, rz=132.89)
    return s3d.group(name, swinging_half_piece)


def clamp_half(name, w=15, d=8, h=15, outer_d=22, inner_d=18, eye_d=4, pin_d=2, bore_d=2.2):
    cx = w / 2 - eye_d / 2
    cz = -h / 2 + eye_d / 2
    outline = s3d.poly(
        [
            s3d.arc(center=(cx, cz), r=outer_d / 2, start=90, end=180),
            (cx - inner_d / 2, cz),
            s3d.arc(center=(cx, cz), r=inner_d / 2, start=180, end=90),
        ]
    )
    strap = s3d.extrude(name, outline, d, both=True)
    lower_trim = s3d.at(end_relief("lower_relief", w, h, inner_d, -cx, -cz, d / 2), z=d / 4)
    upper_trim = s3d.at(end_relief("upper_relief", w, h, inner_d, -cx, -cz, d / 2), z=-d / 4)
    lower_window = s3d.at(s3d.extrude("lower_window", s3d.rect(w * 2, h), d, both=True), y=-h / 2)
    upper_window = s3d.at(s3d.extrude("upper_window", s3d.rect(w, h * 2), d, both=True), x=w / 2)
    lower_trim = s3d.intersect(lower_trim, lower_window)
    upper_trim = s3d.intersect(upper_trim, upper_window)
    strap = s3d.cut(strap, lower_trim, upper_trim)
    eye = s3d.at(s3d.cylinder("eye", eye_d, d / 2), x=-cx, y=cz, z=-d / 2)
    hinge = s3d.at(s3d.cylinder("hinge", eye_d, d / 2), x=cx, y=-cz)
    pin = s3d.at(s3d.cylinder("pin", pin_d, d / 2), x=cx, y=-cz, z=-d / 2)
    strap = s3d.join(strap, eye, hinge, pin)
    strap = hinge_bore(strap, bore_d, -cx, cz)
    return s3d.at(strap, rx=90)


def end_relief(name, w, h, diameter, x, y, depth):
    block = s3d.extrude(name, s3d.rect(w * 2, h * 2), depth, both=True)
    return s3d.hole(block, diameter, on=(x, y))


def hinge_bore(ob, diameter, x, y):
    return s3d.hole(ob, diameter, on=(x, y))
