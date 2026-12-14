import math

import sand3d as s3d


def sliding_bracket_alone():
    b0 = sliding_bracket_body()
    return s3d.assembly("sliding_bracket_alone", b0)


def sliding_bracket_body():
    return s3d.group(
        "sliding_bracket_body",
        s3d.transform(sliding_bracket("sliding_bracket"), x=0, y=0, z=43.66, rx=0, ry=0, rz=0),
    )


def sliding_bracket(
    name,
    w=38.1,
    d=16.51,
    h=87.31,
    rail=6.1,
    gap=2.54,
    ear_width=10.92,
    shoulder_z=19.85,
    ear_base=25.75,
    bore_z=31.75,
    crown_r=5.08,
    corner_r=2.54,
    bore_d=7.11,
    counter_d=11.43,
    counter_depth=4.32,
):
    bottom = -h / 2
    outer = w / 2
    ear_outer = gap / 2 + ear_width
    outline = s3d.poly(
        [
            (0, bottom),
            (outer - corner_r, bottom),
            s3d.arc(center=(outer - corner_r, bottom + corner_r), r=corner_r, start=270, end=360),
            (outer, shoulder_z - corner_r),
            s3d.arc(center=(outer - corner_r, shoulder_z - corner_r), r=corner_r, start=0, end=90),
            (ear_outer + corner_r, shoulder_z),
            s3d.arc(
                center=(ear_outer + corner_r, shoulder_z + corner_r), r=corner_r, start=270, end=180
            ),
            (ear_outer, ear_base),
            (gap / 2, ear_base),
            (gap / 2, shoulder_z - rail),
            (0, shoulder_z - rail),
        ]
    )
    half = s3d.extrude(name, outline, d, both=True)
    half = s3d.at(half, rx=90)
    body = s3d.join(half, s3d.transform(s3d.copy(half), mirror="x"))
    body = open_window(body, w - 2 * rail, shoulder_z - rail, bottom + rail, d)
    ears = make_ear("ear", d, h / 2, ear_base, crown_r, ear_width)
    ears = s3d.at(ears, on=s3d.Frame((gap / 2, 0, 0), normal=(1, 0, 0)))
    s3d.join(body, ears, s3d.transform(s3d.copy(ears), mirror="x"))
    s3d.hole(body, bore_d, on=s3d.Frame((outer, 0, bore_z), normal=(1, 0, 0)))
    s3d.hole(
        body, counter_d, depth=counter_depth, on=s3d.Frame((ear_outer, 0, bore_z), normal=(1, 0, 0))
    )
    s3d.pocket(
        body,
        s3d.polygon(6, counter_d),
        depth=ear_width - counter_depth,
        on=s3d.Frame((-ear_outer, 0, bore_z), normal=(-1, 0, 0)),
    )
    return body


def open_window(body, width, top, bottom, depth):
    tool = s3d.extrude("window", s3d.rect(width, depth * 2), top - bottom, both=True)
    return s3d.cut(body, s3d.at(tool, z=(top + bottom) / 2))


def make_ear(name, depth, top, bottom, radius, width):
    profile = s3d.poly(
        [
            (-depth / 2, bottom),
            (depth / 2, bottom),
            (depth / 2, top - radius),
            s3d.arc(center=(depth / 2 - radius, top - radius), r=radius, start=0, end=90),
            (-depth / 2 + radius, top),
            s3d.arc(center=(-depth / 2 + radius, top - radius), r=radius, start=90, end=180),
        ]
    )
    return s3d.extrude(name, profile, width)
