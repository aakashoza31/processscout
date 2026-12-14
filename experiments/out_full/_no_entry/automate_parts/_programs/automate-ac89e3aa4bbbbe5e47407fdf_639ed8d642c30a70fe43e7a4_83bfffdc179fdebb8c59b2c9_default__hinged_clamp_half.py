import math

import sand3d as s3d


def hinged_clamp_half_alone():
    b0 = hinged_clamp_half_body()
    return s3d.assembly("hinged_clamp_half_alone", b0)


def hinged_clamp_half_body():
    return s3d.group(
        "hinged_clamp_half_body",
        s3d.transform(hinged_clamp_half("hinged_clamp_half"), x=0, y=0, z=11.92, rx=0, ry=0, rz=0),
    )


def hinged_clamp_half(
    name,
    w=27.03,
    length=54.2,
    h=23.84,
    groove_d=22,
    pitch=22.5,
    saddle_z=2.84,
    end_r=3,
    tilt=3,
    lip_d=12.2,
    back_d=16.3,
    step_d=20.4,
    step_l=4.5,
    lip_l=3.5,
    back_l=2.9,
    rim_r=1,
):
    width = w - h / 20 - rim_r / 2
    height = h - w / 20 - rim_r / 2
    span = length - rim_r / 2
    body = s3d.extrude(name, s3d.rect(width, span, r=end_r), height, both=True)
    body = saddle_pair(body, width + 2, height, lip_d, pitch, saddle_z, 0)
    body = saddle_pair(body, width - lip_l, height, back_d, pitch, saddle_z, -lip_l / 2)
    body = saddle_pair(
        body,
        width - back_l - lip_l - step_l,
        height,
        groove_d,
        pitch,
        saddle_z,
        (back_l - lip_l - step_l) / 2,
    )
    body = saddle_pair(
        body, step_l, height, step_d, pitch, saddle_z, width / 2 - lip_l - step_l / 2
    )
    body = lower_web(body, width, height, pitch - lip_d, lip_l + step_l, rim_r)
    body = rear_clearance(body, width, span, height, lip_l + step_l, pitch, saddle_z)
    body = s3d.fillet(body, rim_r, edges="top")
    return s3d.transform(body, ry=tilt)


def saddle_pair(body, width, height, diameter, pitch, z, x):
    radius = diameter / 2
    outline = s3d.poly(
        [
            (-radius, height),
            (-radius, 0),
            s3d.arc(center=(0, 0), r=radius, start=180, end=360),
            (radius, height),
        ]
    )
    tool = s3d.extrude("saddles", outline, width, both=True)
    frames = s3d.grid(1, 2, 0, pitch, on=s3d.Frame((x, 0.5, z)))
    return s3d.cut(body, s3d.at(tool, on=frames, rx=90, rz=90))


def lower_web(body, width, height, gap, front, level):
    tool = s3d.box("web relief", width - front + 2, gap, height)
    tool = s3d.at(tool, x=-front / 2 - 1, y=0.5, z=level)
    return s3d.cut(body, tool)


def rear_clearance(body, width, length, height, depth, pitch, z):
    profile = s3d.poly(
        [
            (pitch - z, -z),
            (length / 2 + 1, -height / 2 + 1),
            (length / 2 + 1, height),
            (pitch - z, height),
        ]
    )
    tool = s3d.extrude("hinge clearance", profile, depth + 1)
    tool = s3d.at(tool, x=-width / 2 - 1, rx=90, rz=90)
    return s3d.cut(body, tool)
