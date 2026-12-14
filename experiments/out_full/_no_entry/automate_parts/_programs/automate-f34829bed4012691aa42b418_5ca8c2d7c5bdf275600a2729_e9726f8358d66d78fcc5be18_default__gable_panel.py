import math

import sand3d as s3d


def gable_panel_alone():
    b0 = gable_panel_body()
    return s3d.assembly("gable_panel_alone", b0)


def gable_panel_body():
    return s3d.group(
        "gable_panel_body",
        s3d.transform(gable_panel("gable_panel"), x=0, y=0, z=350, rx=0, ry=0, rz=0),
    )


def gable_panel(name, thickness=18, width=300, height=700):
    return s3d.extrude(
        name,
        s3d.poly(
            [
                (-thickness / 2, -width / 2),
                (thickness / 2, -width / 2 + thickness),
                (thickness / 2, width / 2),
                (-thickness / 2, width / 2),
            ]
        ),
        height,
        both=True,
    )
