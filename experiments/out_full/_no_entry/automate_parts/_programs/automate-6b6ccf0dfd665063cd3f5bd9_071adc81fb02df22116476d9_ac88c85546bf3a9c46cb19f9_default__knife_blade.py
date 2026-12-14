import math

import sand3d as s3d


def knife_blade_alone():
    b0 = knife_blade_body()
    return s3d.assembly("knife_blade_alone", b0)


def knife_blade_body():
    return s3d.group(
        "knife_blade_body",
        s3d.transform(knife_blade("knife_blade"), x=0, y=0, z=17.95, rx=0, ry=0, rz=0),
    )


def knife_blade(
    name,
    length=112.5,
    thickness=5.08,
    height=34.93,
    hole_d=6.35,
    heel_x=43.45,
    heel_z=3.74,
    heel_d=25.08,
    relief_d=16.51,
    relief_x=39,
    relief_z=-17.05,
    slot_bottom=2.47,
    slot_top=5.01,
):
    tip = -length / 2 - 0.3223
    right = heel_x + heel_d / 2
    top = height / 2
    bottom = -top
    outline = s3d.poly(
        [
            (tip, heel_z + 1),
            s3d.spline([(tip, heel_z + 1), (-48, 11), (-37, 13), (-12, 14), (25, 14)]),
            s3d.tangent_arc((27, 16)),
            (27, top),
            (heel_x, top),
            (heel_x, heel_z + heel_d / 2),
            s3d.arc(center=(heel_x, heel_z), r=heel_d / 2, start=90, end=0),
            (right, slot_top),
            (right - hole_d, slot_top),
            (right - hole_d, slot_bottom),
            (right, slot_bottom),
            s3d.arc(center=(heel_x, heel_z), r=heel_d / 2, start=-6, end=-90),
            (relief_x, relief_z + relief_d / 2),
            s3d.arc(center=(relief_x, relief_z), r=relief_d / 2, start=90, end=180),
            (relief_x - relief_d / 2, bottom),
            s3d.spline(
                [
                    (relief_x - relief_d / 2, bottom),
                    (2, -16.5),
                    (-22, -14.5),
                    (-40, -10),
                    (tip, heel_z + 1),
                ]
            ),
        ]
    )
    blade = s3d.at(s3d.extrude(name, outline, thickness, both=True), rx=90)
    blade = grind(blade, length, thickness, height)
    return s3d.hole(blade, hole_d, on=s3d.Frame((heel_x, 0, -0.54), normal=(0, 1, 0)))


def grind(blade, length, thickness, height):
    section = s3d.poly(
        [
            (-thickness / 2, height / 2),
            (thickness / 2, height / 2),
            (thickness / 2, 0),
            (0, -height / 2),
            (-thickness / 2, 0),
        ]
    )
    tool = s3d.extrude("grind envelope", section, length * 2, both=True)
    tool = s3d.at(tool, rx=90, rz=90)
    return s3d.intersect(blade, tool)
