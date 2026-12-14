import math

import sand3d as s3d


def toothed_timing_belt_alone():
    b0 = toothed_timing_belt_body()
    return s3d.assembly("toothed_timing_belt_alone", b0)


def toothed_timing_belt_body():
    return s3d.group(
        "toothed_timing_belt_body",
        s3d.transform(
            toothed_timing_belt("toothed_timing_belt"), x=0, y=0, z=2.25, rx=0, ry=0, rz=0
        ),
    )


def toothed_timing_belt(
    name, length=31.3, width=25, height=4.5, band=6, pitch=10, tooth_root=6, tooth_tip=3.5, bore=0.5
):
    skin = bore
    web = 2
    root_z = height / 2 - web
    belt = s3d.at(
        s3d.extrude(name, s3d.rect(length, width), skin, both=True), z=(height - skin) / 2
    )
    edge = s3d.at(
        s3d.extrude("edge_web", s3d.rect(length, band), web, both=True),
        y=(width - band) / 2,
        z=(height - web) / 2,
    )
    tooth = tooth_profile(tooth_root, tooth_tip, root_z + height / 2, band, bore)
    teeth = s3d.at(tooth, on=s3d.grid(3, 1, pitch), y=(width - band) / 2, z=root_z)
    edge = s3d.join(edge, teeth)
    edge = cord_bores(edge, length, width, band, bore, root_z + bore)
    other = s3d.transform(s3d.copy(edge), mirror="y")
    belt = s3d.join(belt, edge, other)
    s3d.hole(belt, 2, on=s3d.grid(3, 1, pitch / 2))
    return belt


def tooth_profile(root, tip, depth, band, radius):
    profile = s3d.poly(
        [(-root / 2, 0), (-tip / 2, -depth), (tip / 2, -depth), (root / 2, 0)], fillet=radius
    )
    return s3d.at(s3d.extrude("tooth", profile, band, both=True), rx=90)


def cord_bores(edge, length, width, band, diameter, z):
    frame = s3d.Frame((length / 2, (width - band) / 2, z), normal=(1, 0, 0))
    return s3d.hole(edge, diameter, on=s3d.grid(5, 1, band / 5, on=frame))
