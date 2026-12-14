import math

import sand3d as s3d


def top_lid_alone():
    b0 = top_lid_body()
    return s3d.assembly("top_lid_alone", b0)


def top_lid_body():
    return s3d.group(
        "top_lid_body",
        s3d.transform(top_lid("top_lid"), x=0, y=0, z=12.5, rx=0, ry=0, rz=0),
    )


def top_lid(
    name,
    diameter=250,
    height=25,
    rim=2,
    rib=7,
    web=5,
    opening=220,
    small_hole=25,
    large_hole=50,
    pitch_radius=87.5,
    track=3,
):
    part = s3d.extrude(name, s3d.circle(diameter), height, both=True)
    s3d.hole(part, diameter - 2 * rim)
    sheet = s3d.at(s3d.extrude("web", s3d.circle(diameter - rim), web), z=height / 2 - 2 * web)
    lower_opening(sheet, opening / 2, web)
    perforations(sheet, small_hole, large_hole, pitch_radius)
    s3d.join(part, sheet)
    spokes = s3d.extrude("spokes", s3d.rect(rib, diameter - rim), height, both=True)
    twin = s3d.transform(s3d.copy(spokes), rz=90)
    s3d.join(part, spokes, twin)
    brace = s3d.at(
        s3d.extrude("diagonal", s3d.rect(rib, opening / 2 + rib), web),
        x=-opening / (4 * math.sqrt(2)),
        y=-opening / (4 * math.sqrt(2)),
        z=height / 2 - 2 * web,
        rz=-45,
    )
    s3d.join(part, brace)
    curved_brace(part, large_hole * 3, web, height / 2 - 2 * web)
    cross_tracks(part, track, diameter, web)
    return part


def lower_opening(ob, radius, depth):
    profile = s3d.poly(
        [(-radius, 0), s3d.arc(center=(0, 0), r=radius, start=180, end=360), (-radius, 0)]
    )
    s3d.pocket(ob, profile, depth=depth, on=ob.face("top"))


def perforations(ob, small, large, radius):
    top = ob.face("top")
    s3d.hole(ob, small, on=s3d.ring(3, radius, start=90 + 45 / 2, angle=45, on=top))
    s3d.hole(ob, small, on=s3d.ring(2, large, start=90 + 45 / 2, angle=45, on=top))
    s3d.hole(ob, small, on=s3d.ring(1, large - 2 * (large / 10), start=45, on=top))
    s3d.hole(ob, large, on=s3d.ring(2, radius, start=45 / 2, angle=45, on=top))


def curved_brace(ob, inner, thickness, z):
    profile = s3d.poly(
        [(0, 0), (inner, 0), s3d.arc(center=(0, 0), r=inner, start=0, end=-90), (0, 0)]
    )
    curved = s3d.at(s3d.extrude("curved_brace", s3d.circle(inner + 2 * thickness), thickness), z=z)
    s3d.hole(curved, inner)
    quadrant = s3d.at(s3d.extrude("quadrant", profile, thickness), z=z)
    s3d.intersect(curved, quadrant)
    s3d.join(ob, curved)


def cross_tracks(ob, width, length, depth):
    top = s3d.bbox(ob, "+Z")
    s3d.pocket(ob, s3d.rect(width, length + width), depth=depth, on=top)
    s3d.pocket(ob, s3d.rect(length + width, width), depth=depth, on=top)
