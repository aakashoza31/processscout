import math

import sand3d as s3d


def cabinet_edge_rail_alone():
    b0 = cabinet_edge_rail_body()
    return s3d.assembly("cabinet_edge_rail_alone", b0)


def cabinet_edge_rail_body():
    return s3d.group(
        "cabinet_edge_rail_body",
        s3d.transform(cabinet_edge_rail("cabinet_edge_rail"), x=0, y=0, z=7.5, rx=0, ry=0, rz=0),
    )


def cabinet_edge_rail(name, length=800, width=15, height=15, thickness=1.5):
    profile = s3d.poly(
        [
            (-width / 2, -height / 2),
            (-width / 2 + thickness, -height / 2),
            (-width / 2 + thickness, height / 2 - thickness),
            (width / 2, height / 2 - thickness),
            (width / 2, height / 2),
            (-width / 2, height / 2),
        ]
    )
    rail = s3d.extrude(name, profile, length, both=True)
    return s3d.transform(s3d.at(rail, ry=90), mirror="y")
