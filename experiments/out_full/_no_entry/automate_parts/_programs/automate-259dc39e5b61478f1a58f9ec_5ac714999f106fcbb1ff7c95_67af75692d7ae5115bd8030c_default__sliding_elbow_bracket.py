import math

import sand3d as s3d


def sliding_elbow_bracket_alone():
    b0 = sliding_elbow_bracket_body()
    return s3d.assembly("sliding_elbow_bracket_alone", b0)


def sliding_elbow_bracket_body():
    return s3d.group(
        "sliding_elbow_bracket_body",
        s3d.transform(
            sliding_elbow_bracket("sliding_elbow_bracket"), x=0, y=0, z=18.1, rx=0, ry=0, rz=0
        ),
    )


def sliding_elbow_bracket(name, length=60, width=12.3, height=36.15, bore=8.3, root_d=7.7, bevel=3):
    bottom = -height / 2
    base_z = bottom + width / 2
    rail_top = bottom + width
    half = width / 2
    root = root_d / 2
    top = height / 2
    profile = s3d.poly(
        [
            (-length / 2 - bevel, bottom),
            (length / 2 + bevel, bottom),
            (length / 2 + bevel, rail_top),
            (half + root, rail_top),
            s3d.arc(center=(half + root, rail_top + root), r=root, start=270, end=180),
            (half, top + bevel),
            (-half, top + bevel),
            (-half, rail_top + root),
            s3d.arc(center=(-half - root, rail_top + root), r=root, start=0, end=-90),
            (-length / 2 - bevel, rail_top),
        ]
    )
    body = s3d.extrude(name, profile, width, both=True)
    body = s3d.chamfer(body, bevel, edges="top bottom")
    body = s3d.at(body, rx=90)
    trim = s3d.extrude("limits", s3d.rect(length, width), height, both=True)
    body = s3d.intersect(body, trim)
    return drill_passages(body, length, top, base_z, bore, height - width)


def drill_passages(body, length, top, base_z, bore, depth):
    body = s3d.hole(
        body, bore, on=s3d.Frame((length / 2, 0, base_z), normal=(1, 0, 0)), depth=length
    )
    body = s3d.hole(body, bore, on=s3d.Frame((0, 0, top)), depth=depth)
    return body
