import math

import sand3d as s3d


def split_shaft_collar_alone():
    b0 = split_shaft_collar_body()
    return s3d.assembly("split_shaft_collar_alone", b0)


def split_shaft_collar_body():
    return s3d.group(
        "split_shaft_collar_body",
        s3d.transform(split_shaft_collar("split_shaft_collar"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def split_shaft_collar(
    name,
    length=24.33,
    width=12.4,
    height=10,
    bore_d=8.4,
    bore_x=-0.97,
    screw_d=3.3,
    split=1.5,
    end_pitch=16.34,
    end_x=7.67,
    end_radius=4,
    recess_d=12.21,
    end_recess=10,
    cheek=3,
):
    left = end_x - end_pitch
    round_x = -length / 2 + end_radius
    shoulder = length / 2 - height / 2
    tip_z = height / 2 - (length / 2 - shoulder) * math.tan(math.radians(30))
    profile = s3d.poly(
        [
            (round_x, -height / 2),
            (shoulder, -height / 2),
            (length / 2, -tip_z),
            (length / 2, tip_z),
            (shoulder, height / 2),
            (round_x, height / 2),
            s3d.arc(center=(round_x, height / 2 - end_radius), r=end_radius, start=90, end=180),
            (-length / 2, -height / 2 + end_radius),
            s3d.arc(center=(round_x, -height / 2 + end_radius), r=end_radius, start=180, end=270),
        ]
    )
    body = s3d.at(s3d.extrude(name, profile, width, both=True), rx=90)
    body = trim_plan(body, length, width, height, shoulder, bore_x)
    s3d.hole(body, bore_d, on=s3d.Frame((bore_x, 0, height / 2)))
    slot = s3d.at(
        s3d.extrude("split", s3d.rect(length / 2 - bore_x, split), height, both=True),
        x=(length / 2 + bore_x) / 2,
    )
    s3d.cut(body, slot)
    s3d.hole(body, screw_d, on=s3d.Frame((left, width / 2, 0), (0, 1, 0)))
    s3d.hole(body, screw_d, on=s3d.Frame((end_x, width / 2, 0), (0, 1, 0)))
    counterbores(body, left, recess_d, width / 2, (width - 2) / 2)
    counterbores(body, end_x, end_recess, width / 2, split / 2 + cheek)
    return body


def counterbores(body, x, diameter, outer, inner):
    s3d.hole(body, diameter, depth=outer - inner, on=s3d.Frame((x, outer, 0), (0, 1, 0)))
    s3d.hole(body, diameter, depth=outer - inner, on=s3d.Frame((x, -outer, 0), (0, -1, 0)))


def trim_plan(body, length, width, height, shoulder, bore_x):
    cutter = s3d.extrude(
        "taper",
        s3d.poly(
            [
                (-bore_x, width / 2),
                (shoulder, width / 2 - 1),
                (length / 2, width / 2 - 1),
                (length / 2, width),
                (-bore_x, width),
            ]
        ),
        height,
        both=True,
    )
    other = s3d.transform(s3d.copy(cutter), mirror="y")
    return s3d.cut(body, cutter, other)
