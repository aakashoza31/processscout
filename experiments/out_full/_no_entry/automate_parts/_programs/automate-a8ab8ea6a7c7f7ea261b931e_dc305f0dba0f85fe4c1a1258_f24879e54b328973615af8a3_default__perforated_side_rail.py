import math

import sand3d as s3d


def perforated_side_rail_alone():
    b0 = perforated_side_rail_body()
    return s3d.assembly("perforated_side_rail_alone", b0)


def perforated_side_rail_body():
    return s3d.group(
        "perforated_side_rail_body",
        s3d.transform(
            perforated_side_rail("perforated_side_rail"), x=0, y=0, z=25.4, rx=0, ry=0, rz=0
        ),
    )


def perforated_side_rail(name, thickness=4.76, length=450.85, height=50.8, bore=22.23):
    rail = s3d.extrude(name, s3d.rect(thickness, length), height, both=True)
    s3d.hole(
        rail,
        bore,
        on=[s3d.local(rail, y=-179.39, z=-9.52, ry=90), s3d.local(rail, y=179.39, z=-9.52, ry=90)],
    )
    return rail
