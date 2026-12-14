import math

import sand3d as s3d


def rear_sight_alone():
    b0 = rear_sight_body()
    return s3d.assembly("rear_sight_alone", b0)


def rear_sight_body():
    return s3d.group(
        "rear_sight_body",
        s3d.transform(rear_sight("rear_sight"), x=0, y=0, z=7.99, rx=0, ry=0, rz=0),
    )


def rear_sight(
    name,
    width=25,
    depth=10,
    height=15.98,
    base_height=5,
    web_depth=4.9,
    top_width=7.4,
    bore_d=7,
    bore_z=2.08,
):
    bottom = -height / 2
    ledge = bottom + base_height
    shoulder = -depth / 2 + web_depth
    base = sloping_base(name, width, depth, bottom, ledge, shoulder)
    outline = s3d.poly(
        [
            (-width / 2, ledge),
            (width / 2, ledge),
            (top_width / 2, height / 2),
            (-top_width / 2, height / 2),
        ]
    )
    web = s3d.at(
        s3d.extrude("web", outline, web_depth, both=True), rx=90, y=-depth / 2 + web_depth / 2
    )
    sight = s3d.join(base, web)
    s3d.hole(sight, bore_d, on=s3d.Frame((0, shoulder, bore_z), (0, 1, 0)))
    return sight


def sloping_base(name, width, depth, bottom, ledge, shoulder):
    profile = s3d.poly(
        [(-depth / 2, bottom), (depth / 2, bottom), (shoulder, ledge), (-depth / 2, ledge)]
    )
    return s3d.at(s3d.extrude(name, profile, width, both=True), rx=90, rz=90)
