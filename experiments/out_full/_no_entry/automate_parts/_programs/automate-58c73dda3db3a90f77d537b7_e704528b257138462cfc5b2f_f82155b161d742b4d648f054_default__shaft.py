import math

import sand3d as s3d


def shaft_alone():
    b0 = shaft_body()
    return s3d.assembly("shaft_alone", b0)


def shaft_body():
    return s3d.group(
        "shaft_body",
        s3d.transform(shaft("shaft"), x=0, y=0, z=15.88, rx=0, ry=0, rz=0),
    )


def shaft(
    name,
    d=6.35,
    length=31.75,
    relief_d=5.84,
    relief_z=-13.07,
    relief_h=0.74,
    flat_y=1.59,
    flat_z=9.52,
):
    core = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.chamfer(core, (d - relief_d) / 2, edges="top bottom", angle=45)
    relief(core, d, relief_d, relief_z, relief_h)
    end_slot(core, d, flat_y, flat_z, length / 2)
    return core


def relief(ob, d, neck_d, z, h):
    tool = s3d.extrude("relief", s3d.circle(d), h, both=True)
    inner = s3d.extrude("inner", s3d.circle(neck_d), h * 2, both=True)
    s3d.cut(tool, inner)
    s3d.cut(ob, s3d.at(tool, z=z))


def end_slot(ob, d, half_width, bottom, top):
    tool = s3d.box("slot", half_width * 2, d, top - bottom)
    s3d.cut(ob, s3d.at(tool, y=half_width + d / 2, z=bottom))
