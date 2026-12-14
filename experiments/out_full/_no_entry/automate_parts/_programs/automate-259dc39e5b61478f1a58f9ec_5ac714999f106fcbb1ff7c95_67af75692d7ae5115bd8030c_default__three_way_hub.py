import math

import sand3d as s3d


def three_way_hub_alone():
    b0 = three_way_hub_body()
    return s3d.assembly("three_way_hub_alone", b0)


def three_way_hub_body():
    return s3d.group(
        "three_way_hub_body",
        s3d.transform(three_way_hub("three_way_hub"), x=0, y=0, z=18.3, rx=0, ry=0, rz=0),
    )


def three_way_hub(
    name, size=36.15, width=12.3, corner=3, bore=8.3, depth=20, bend=10, overlap=0.02
):
    half = size / 2
    axis = half - width / 2
    centre = axis - bend
    profile = s3d.rect(width, width, chamfer=corner)
    stem = s3d.at(
        s3d.extrude(name, profile, depth + overlap), x=axis, y=axis, z=half - depth - overlap
    )
    arm = s3d.at(s3d.extrude("arm", profile, depth + overlap), ry=90, x=-half, y=axis, z=-axis)
    twin = s3d.at(s3d.extrude("twin", profile, depth + overlap), rx=-90, x=axis, y=-half, z=-axis)
    hub = s3d.join(stem, arm, twin)
    elbow = s3d.revolve("elbow", elbow_profile(width, corner, bend), angle=90)
    void = s3d.revolve(
        "bent_bore", s3d.poly([s3d.arc(center=(bend, 0), r=bore / 2, start=0, end=360)]), angle=90
    )
    elbow = s3d.cut(elbow, void)
    xy = s3d.at(s3d.copy(elbow), x=centre, y=centre, z=-axis)
    xz = s3d.at(s3d.copy(elbow), rx=-90, x=centre, y=axis, z=-centre)
    yz = s3d.at(elbow, rx=-90, rz=90, x=axis, y=centre, z=-centre)
    hub = s3d.join(hub, xy, xz, yz)
    return drill_ends(hub, bore, depth + overlap, axis, half)


def elbow_profile(width, corner, bend):
    r = width / 2
    return s3d.poly(
        [
            (bend - r, -r + corner),
            (bend - r + corner, -r),
            (bend + r - corner, -r),
            (bend + r, -r + corner),
            (bend + r, r - corner),
            (bend + r - corner, r),
            (bend - r + corner, r),
            (bend - r, r - corner),
        ]
    )


def drill_ends(hub, bore, depth, axis, half):
    for frame in (
        s3d.Frame((axis, axis, half)),
        s3d.Frame((-half, axis, -axis), normal=(-1, 0, 0)),
        s3d.Frame((axis, -half, -axis), normal=(0, -1, 0)),
    ):
        hub = s3d.hole(hub, bore, depth=depth, on=frame)
    return hub
