import math

import sand3d as s3d


def cabinet_case_alone():
    b0 = cabinet_case_body()
    return s3d.assembly("cabinet_case_alone", b0)


def cabinet_case_body():
    return s3d.group(
        "cabinet_case_body",
        s3d.transform(cabinet_case("cabinet_case"), x=0, y=0, z=914.4, rx=0, ry=0, rz=0),
    )


def cabinet_case(name, width=1219.2, depth=628.65, height=1828.8):
    wall = 19.05
    outside = s3d.extrude(name, s3d.rect(width, depth), height, both=True)
    cavity = s3d.at(
        s3d.extrude(
            "cavity", s3d.rect(width - 2 * wall, depth - wall), height - 2 * wall, both=True
        ),
        y=-wall / 2,
    )
    return s3d.cut(outside, cavity)
