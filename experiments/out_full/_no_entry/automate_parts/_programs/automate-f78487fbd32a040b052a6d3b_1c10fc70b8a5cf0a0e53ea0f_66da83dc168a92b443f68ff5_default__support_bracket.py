import math

import sand3d as s3d


def support_bracket_alone():
    b0 = support_bracket_body()
    return s3d.assembly("support_bracket_alone", b0)


def support_bracket_body():
    return s3d.group(
        "support_bracket_body",
        s3d.transform(support_bracket("support_bracket"), x=0, y=0, z=177.8, rx=0, ry=0, rz=0),
    )


def support_bracket(name, w=304.8, d=152.4, h=355.6, t=25.4, lip_h=38.1, foot_step=70.55):
    outline = s3d.poly(
        [
            (-w / 2, -h / 2),
            (w / 2, -h / 2),
            (w / 2, 2 * t),
            (0, 2 * t),
            (0, 2 * t + lip_h),
            (-t, 2 * t + lip_h),
            (-t, t),
            (w / 2 - t, t),
            (w / 2 - t, -h / 2 + t),
            (-w / 2 + t, -h / 2 + t),
            (-w / 2 + t, h / 2 - t),
            (0, h / 2 - t),
            (0, h / 2),
            (-w / 2, h / 2),
        ]
    )
    bracket = s3d.at(s3d.extrude(name, outline, d, both=True), rx=90)
    return relieve_feet(bracket, w, d, h, lip_h, foot_step)


def relieve_feet(bracket, w, d, h, setback, step_height):
    tool = s3d.extrude("foot_relief", s3d.rect(w, setback), step_height)
    tool = s3d.at(tool, y=-d / 2 + setback / 2, z=-h / 2)
    return s3d.cut(bracket, tool)
