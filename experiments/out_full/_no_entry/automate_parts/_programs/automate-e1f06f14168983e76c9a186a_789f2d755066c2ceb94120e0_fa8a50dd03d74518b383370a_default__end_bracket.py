import math

import sand3d as s3d


def end_bracket_alone():
    b0 = end_bracket_body()
    return s3d.assembly("end_bracket_alone", b0)


def end_bracket_body():
    return s3d.group(
        "end_bracket_body",
        s3d.transform(end_bracket("end_bracket"), x=0, y=0, z=311.14, rx=0, ry=0, rz=0),
    )


def end_bracket(name, w=530.55, t=20, h=619.5, wall=2, stem=344.18, neck=190, shoulder=50):
    z0 = -h / 2
    z1 = z0 + 386.14
    tip = (w / 2, z1 + shoulder)
    bend = (stem / 2 + shoulder / 2, h / 2 - shoulder / 2)
    top = (neck / 2, h / 2)
    outline = s3d.poly(
        [
            (-stem / 2, z0),
            (stem / 2, z0),
            (stem / 2, z1),
            tip,
            bend,
            top,
            s3d.arc(
                center=(0, h / 2 + neck),
                r=(neck**2 + (neck / 2) ** 2) ** 0.5,
                start=243.43,
                end=296.57,
            ),
            (-bend[0], bend[1]),
            (-tip[0], tip[1]),
            (-stem / 2, z1),
        ]
    )
    skin = s3d.extrude(name, outline, wall, both=True)
    skin = s3d.at(skin, rx=90, y=(t - wall) / 2)
    back = s3d.transform(s3d.copy(skin), mirror="y")
    panel = s3d.join(skin, back)
    side = rolled_edge("side", [(stem / 2, 0, z0), (stem / 2, 0, z1)], t, wall)
    upper = rolled_edge(
        "shoulder", [(tip[0], 0, tip[1]), (bend[0], 0, bend[1]), (top[0], 0, top[1])], t, wall
    )
    return s3d.join(
        panel,
        side,
        s3d.transform(s3d.copy(side), mirror="x"),
        upper,
        s3d.transform(s3d.copy(upper), mirror="x"),
    )


def rolled_edge(name, path, d, wall):
    rail = s3d.wire(name, path, d, fillet=d)
    return s3d.shell(rail, wall, open="start end")
