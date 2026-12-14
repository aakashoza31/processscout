import math

import sand3d as s3d


def dovetail_block_alone():
    b0 = dovetail_block_body()
    return s3d.assembly("dovetail_block_alone", b0)


def dovetail_block_body():
    return s3d.group(
        "dovetail_block_body",
        s3d.transform(dovetail_block("dovetail_block"), x=0, y=0, z=15.65, rx=0, ry=0, rz=0),
    )


def dovetail_block(name, length=25.4, width=31.3, core=19.5, tongue=12.5, neck=6.5, clearance=0.8):
    profile = dovetail_outline(length, width, core, tongue, neck, clearance)
    vertical = s3d.at(s3d.extrude(name, profile, width, both=True), rx=90)
    horizontal = s3d.at(s3d.extrude("cross_profile", profile, width, both=True), rx=180)
    block = s3d.intersect(vertical, horizontal)
    return clear_crossings(block, length, width, core, clearance)


def dovetail_outline(length, width, core, tongue, neck, clearance):
    a = length / 2
    b = width / 2
    c = core / 2
    t = tongue / 2
    n = neck / 2
    g = (tongue + clearance) / 2
    h = (neck + clearance) / 2
    return s3d.poly(
        [
            (-a, -b),
            (-h, -b),
            (-g, -c),
            (g, -c),
            (h, -b),
            (a, -b),
            (a, c),
            (n, c),
            (t, b),
            (-t, b),
            (-n, c),
            (-a, c),
        ]
    )


def clear_crossings(block, length, width, core, clearance):
    depth = (width - core) / 2
    centre = (width + core) / 4
    tool = s3d.transform(
        s3d.extrude(
            "corner_clearance",
            s3d.rect(length + clearance, depth + clearance),
            depth + clearance,
            both=True,
        ),
        y=centre,
        z=centre,
    )
    opposite = s3d.transform(s3d.copy(tool), rx=180)
    return s3d.cut(block, tool, opposite)
