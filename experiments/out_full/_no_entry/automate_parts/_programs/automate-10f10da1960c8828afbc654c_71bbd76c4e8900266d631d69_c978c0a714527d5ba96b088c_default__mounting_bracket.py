import math

import sand3d as s3d


def mounting_bracket_alone():
    b0 = mounting_bracket_body()
    return s3d.assembly("mounting_bracket_alone", b0)


def mounting_bracket_body():
    return s3d.group(
        "mounting_bracket_body",
        s3d.transform(mounting_bracket("mounting_bracket"), x=0, y=0, z=50.8, rx=0, ry=0, rz=0),
    )


def mounting_bracket(name, w=25.4, d=19.05, h=101.6, bore_d=9.53):
    web_w = w / 4
    flange_w = 3 * w / 4
    plate_t = h / 32
    gap = h * 0.0375
    web = s3d.at(s3d.box("web", web_w, d, h), x=-w / 2 + web_w / 2, z=-h / 2)
    flange = s3d.at(
        s3d.box("flange", flange_w, d, plate_t), x=w / 2 - flange_w / 2, z=h / 2 - plate_t
    )
    lower = s3d.transform(s3d.copy(flange), mirror="z")
    inner = s3d.at(s3d.copy(flange), z=h / 2 - 2 * plate_t - gap)
    inner_lower = s3d.transform(s3d.copy(inner), mirror="z")
    part = s3d.join(web, flange, lower, inner, inner_lower)
    x_hole = w / 2 - flange_w / 2
    s3d.hole(
        part,
        bore_d,
        on=[
            (x_hole, 0, h / 2 - plate_t / 2),
            (x_hole, 0, h / 2 - 1.5 * plate_t - gap),
            (x_hole, 0, -h / 2 + plate_t / 2),
            (x_hole, 0, -h / 2 + 1.5 * plate_t + gap),
        ],
    )
    return part
