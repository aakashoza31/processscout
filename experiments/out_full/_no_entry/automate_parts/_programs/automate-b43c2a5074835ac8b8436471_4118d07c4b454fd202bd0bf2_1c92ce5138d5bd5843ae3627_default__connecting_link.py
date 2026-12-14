import math

import sand3d as s3d


def connecting_link_alone():
    b0 = connecting_link_body()
    return s3d.assembly("connecting_link_alone", b0)


def connecting_link_body():
    return s3d.group(
        "connecting_link_body",
        s3d.transform(connecting_link("connecting_link"), x=0, y=0, z=10.33, rx=0, ry=0, rz=0),
    )


def connecting_link(
    name,
    length=136.5,
    width=39.2,
    thick=15,
    big_d=37,
    small_d=26,
    big_bore=28,
    small_bore=20,
    pitch=105,
    flange=7,
    rib=4,
    groove=7.4,
    blend=16,
):
    left = -(length / 2 - big_d / 2)
    right = left + pitch
    big = s3d.at(s3d.extrude(name, s3d.circle(big_d), thick, both=True), x=left)
    small = s3d.at(s3d.extrude("small_eye", s3d.circle(small_d), thick, both=True), x=right)
    # The broad eye blends into the tapered shank on circular reliefs.
    a = left + big_d / 2
    b = right - small_d / 2
    wa = big_d / 4
    wb = small_d / 4
    outline = s3d.poly(
        [(left, wa), (a, wa), (b, wb), (right, wb), (right, -wb), (b, -wb), (a, -wa), (left, -wa)]
    )
    web = s3d.extrude("shank", outline, flange, both=True)
    part = s3d.join(big, small, web)
    part = recess_web(part, a, b, groove, (flange - rib) / 2, flange)
    s3d.hole(part, big_bore, on=(left, 0))
    s3d.hole(part, small_bore, on=(right, 0))
    return part


def recess_web(part, start, end, width, depth, height):
    profile = s3d.rect(end - start, width, r=depth)
    upper = s3d.Frame(((start + end) / 2, 0, height / 2))
    lower = s3d.Frame(((start + end) / 2, 0, -height / 2), normal=(0, 0, -1))
    s3d.pocket(part, profile, depth=depth, on=upper)
    s3d.pocket(part, profile, depth=depth, on=lower)
    return part
