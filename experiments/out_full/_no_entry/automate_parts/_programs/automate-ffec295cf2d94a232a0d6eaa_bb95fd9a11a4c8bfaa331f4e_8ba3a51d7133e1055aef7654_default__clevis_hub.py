import math

import sand3d as s3d


def clevis_hub_alone():
    b0 = clevis_hub_body()
    return s3d.assembly("clevis_hub_alone", b0)


def clevis_hub_body():
    return s3d.group(
        "clevis_hub_body",
        s3d.transform(clevis_hub("clevis_hub"), x=0, y=0, z=32.5, rx=0, ry=0, rz=0),
    )


def clevis_hub(
    name,
    width=20,
    depth=20,
    height=65,
    hole_d=6.75,
    pitch=13.75,
    shoulder_z=12.35,
    floor_intercept=-4,
    floor_angle=67.5,
):
    radius = width / 2
    axis_z = height / 2 - radius
    stem_h = axis_z + height / 2
    stem = s3d.at(
        s3d.extrude(name, s3d.rect(width, depth), stem_h, both=True), z=(axis_z - height / 2) / 2
    )
    crown = s3d.at(s3d.extrude("crown", s3d.circle(width), depth, both=True), rx=90, z=axis_z)
    stem = s3d.join(stem, crown)
    stem = clevis_slot(
        stem, width, depth, height, 2 * pitch - depth, shoulder_z, floor_intercept, floor_angle
    )
    return transverse_bore(stem, hole_d, axis_z)


def clevis_slot(ob, width, depth, height, gap, shoulder_z, intercept, angle):
    slope = math.tan(math.radians(angle))
    knee_x = (shoulder_z - intercept) / slope
    profile = s3d.poly(
        [
            (-width / 2, intercept - width / 2 * slope),
            (knee_x, shoulder_z),
            (width / 2, shoulder_z),
            (width / 2, height),
            (-width / 2, height),
        ]
    )
    tool = s3d.at(s3d.extrude("slot", profile, gap, both=True), rx=90)
    return s3d.cut(ob, tool)


def transverse_bore(ob, diameter, z):
    return s3d.hole(ob, diameter, on=s3d.Frame((0, 0, z), normal=(0, 1, 0)))
