import math

import sand3d as s3d


def slotted_handle_alone():
    b0 = slotted_handle_body()
    return s3d.assembly("slotted_handle_alone", b0)


def slotted_handle_body():
    return s3d.group(
        "slotted_handle_body",
        s3d.transform(slotted_handle("slotted_handle"), x=0, y=0, z=10.72, rx=0, ry=0, rz=0),
    )


def slotted_handle(
    name, width=29, length=180, height=20, rail=1.96, lug_width=12.45, bore_d=3.5, shoulder=3.78
):
    top = height / 2
    bottom = -top
    start = -length / 2 + height
    end = length / 2
    body = s3d.extrude(
        name,
        s3d.poly(
            [
                (-width / 2, start - shoulder),
                (width / 2, start - shoulder),
                (width / 2, end - 5),
                (width / 2 - 5, end),
                (-width / 2 + 5, end),
                (-width / 2, end - 5),
            ]
        ),
        height,
        both=True,
    )
    body = channel(body, width, rail, start, end - 5, top)
    ramp = s3d.extrude(
        "end slope", s3d.poly([(end - 25, bottom), (end, bottom), (end, 1.5)]), width + 2, both=True
    )
    ramp = s3d.at(ramp, rx=90, rz=90)
    s3d.cut(body, ramp)
    lug = lug_feature(lug_width, height, bore_d, -length / 2 + height / 2)
    return s3d.join(body, lug)


def channel(body, width, rail, start, end, top):
    inner = width / 2 - rail
    valley = inner - 3
    profile = s3d.poly(
        [
            (-inner, top + 1),
            (inner, top + 1),
            (inner, top - 1),
            (valley, top - 6.5),
            (0, top - 1),
            (-valley, top - 6.5),
            (-inner, top - 1),
        ]
    )
    tool = s3d.extrude("twin grooves", profile, end - start, both=True)
    tool = s3d.at(tool, rx=90, y=(start + end) / 2)
    return s3d.cut(body, tool)


def lug_feature(width, diameter, bore_d, y):
    lug = s3d.extrude("lug", s3d.circle(diameter), width, both=True)
    lug = s3d.at(lug, ry=90, y=y)
    outline = s3d.poly(
        [
            (y - diameter / 2, -diameter / 2),
            (y + diameter / 2, -diameter / 2),
            (y + diameter / 2, -3),
            (y + 8, -3),
            (y, 4),
            (y - diameter / 2, 0),
        ]
    )
    clip = s3d.extrude("lug outline", outline, width + 2, both=True)
    clip = s3d.at(clip, rx=90, rz=90)
    s3d.intersect(lug, clip)
    return s3d.hole(lug, bore_d, on=s3d.Frame((width / 2, y, 0), normal=(1, 0, 0)))
