import math

import sand3d as s3d


def end_eyelet_alone():
    b0 = end_eyelet_body()
    return s3d.assembly("end_eyelet_alone", b0)


def end_eyelet_body():
    return s3d.group(
        "end_eyelet_body",
        s3d.transform(end_eyelet("end_eyelet"), x=0, y=0, z=6.29, rx=0, ry=0, rz=0),
    )


def end_eyelet(
    name,
    width=8.98,
    thick=3.175,
    height=12.59,
    bore=6.35,
    ring_z=1.81,
    shoulder_z=-1.37,
    relief_d=1.02,
    relief_pitch=4.92,
    skin=0.01,
):
    ring = s3d.extrude(name, s3d.circle(width), thick, both=True)
    ring = s3d.hole(ring, bore)
    ring = s3d.at(ring, rx=90, z=ring_z)
    ring = s3d.split(ring, s3d.Frame((0, 0, shoulder_z)), keep="above")
    stem_w = relief_pitch - relief_d
    stem_h = shoulder_z + height / 2
    stem = open_stem(stem_w, thick, stem_h, skin)
    stem = s3d.at(stem, z=shoulder_z - stem_h / 2)
    return s3d.join(ring, stem)


def open_stem(width, thick, height, skin):
    stem = s3d.extrude("stem", s3d.rect(width, thick), height, both=True)
    return s3d.shell(stem, skin, open="+X -X")
