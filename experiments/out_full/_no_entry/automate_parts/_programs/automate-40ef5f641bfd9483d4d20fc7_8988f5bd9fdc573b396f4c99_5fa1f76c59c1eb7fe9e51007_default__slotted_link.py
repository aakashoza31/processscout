import math

import sand3d as s3d


def slotted_link_alone():
    b0 = slotted_link_body()
    return s3d.assembly("slotted_link_alone", b0)


def slotted_link_body():
    return s3d.group(
        "slotted_link_body",
        s3d.transform(slotted_link("slotted_link"), x=0, y=0, z=11.12, rx=0, ry=0, rz=0),
    )


def slotted_link(name, length=156.55, thickness=4.76, height=22.23):
    half = length / 2
    lower = -height / 2
    shoulder = 1.59
    crown = height / 2
    lobe = 57.15
    profile = s3d.poly(
        [
            (-half, lower),
            (half, lower),
            (half, -6.35),
            (65, 0),
            (61, 6),
            (lobe, crown),
            (53, 6.5),
            (49, shoulder),
            (-49, shoulder),
            (-53, 6.5),
            (-lobe, crown),
            (-61, 6),
            (-65, 0),
            (-half, -6.35),
        ]
    )
    link = s3d.at(s3d.extrude(name, profile, thickness, both=True), rx=90)
    frames = [
        s3d.bbox(link, "-Y").move(x=-lobe, z=shoulder),
        s3d.bbox(link, "-Y").move(x=lobe, z=shoulder),
    ]
    s3d.hole(link, 6.35, on=frames)
    return link
