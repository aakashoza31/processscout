import math

import sand3d as s3d


def rack_alone():
    b0 = rack_body()
    return s3d.assembly("rack_alone", b0)


def rack_body():
    return s3d.group(
        "rack_body",
        s3d.transform(rack("rack"), x=0, y=0, z=3, rx=0, ry=0, rz=0),
    )


def rack(
    name,
    w=52,
    d=22,
    h=6,
    end=4,
    opening_d=14,
    root_d=17,
    pitch=3.8,
    count=11,
    notch_w=2.2,
    crest_w=1.2,
    relief=2,
):
    base = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    s3d.cut(base, s3d.extrude("opening", s3d.rect(w - 2 * end, opening_d), h + 2, both=True))
    cut_teeth(base, h, opening_d, root_d, pitch, count, notch_w, crest_w, w / 2 - end - relief)
    tool = s3d.extrude("end relief", s3d.rect(end, opening_d), relief)
    tool = s3d.at(tool, x=(w - end) / 2, z=-h / 2)
    other = s3d.transform(s3d.copy(tool), mirror="x")
    return s3d.cut(base, tool, other)


def cut_teeth(base, h, opening_d, root_d, pitch, count, notch_w, crest_w, start):
    profile = s3d.poly(
        [
            (-notch_w / 2, opening_d / 2),
            (-crest_w / 2, root_d / 2),
            (crest_w / 2, root_d / 2),
            (notch_w / 2, opening_d / 2),
        ]
    )
    tool = s3d.extrude("tooth spaces", profile, h + 2, both=True)
    twin = s3d.transform(s3d.copy(tool), mirror="y")
    frames = s3d.grid(count, 1, pitch).move(x=-start + (count - 1) * pitch / 2)
    s3d.cut(base, s3d.at(tool, on=frames), s3d.at(twin, on=frames))
