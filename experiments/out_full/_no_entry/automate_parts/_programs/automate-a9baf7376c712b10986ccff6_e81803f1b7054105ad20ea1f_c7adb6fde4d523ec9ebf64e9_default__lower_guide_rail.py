import math

import sand3d as s3d


def lower_guide_rail_alone():
    b0 = lower_guide_rail_body()
    return s3d.assembly("lower_guide_rail_alone", b0)


def lower_guide_rail_body():
    return s3d.group(
        "lower_guide_rail_body",
        s3d.transform(lower_guide_rail("lower_guide_rail"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def lower_guide_rail(name, length=485, width=20, height=20, bore_d=4.2):
    # Central web and four corner arms form the recognizable four-slot extrusion.
    core = s3d.extrude(
        name,
        s3d.rect(width * 0.32, height * 0.32),
        length,
        both=True,
        on=s3d.Frame(normal=(1, 0, 0)),
    )
    # Long extrusion is along X by turning the normal of the extrusion plane.
    body = s3d.extrude(
        name + "_section",
        s3d.rect(width, height),
        length,
        both=True,
        on=s3d.Frame(normal=(1, 0, 0)),
    )
    # Cut four large open T slots from the cross section with longitudinal tools.
    slot = s3d.extrude(
        "slot",
        s3d.rect(width * 0.42, height * 0.34),
        length,
        both=True,
        on=s3d.Frame(normal=(1, 0, 0)),
    )
    for y in (-width * 0.34, width * 0.34):
        for z in (-height * 0.34, height * 0.34):
            tool = s3d.at(s3d.copy(slot), y=y, z=z)
            body = s3d.cut(body, tool)
    bore = s3d.extrude(
        "bore", s3d.circle(bore_d), length, both=True, on=s3d.Frame(normal=(1, 0, 0))
    )
    body = s3d.cut(body, bore)
    return body
