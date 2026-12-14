import math

import sand3d as s3d


def cabinet_panels_alone():
    b0 = cabinet_panels_body()
    return s3d.assembly("cabinet_panels_alone", b0)


def cabinet_panels_body():
    return s3d.group(
        "cabinet_panels_body",
        s3d.transform(cabinet_panels("cabinet_panels"), x=0, y=0, z=275, rx=0, ry=0, rz=0),
    )


def cabinet_panels(name, width=550, thickness=36, height=550):
    panel = s3d.extrude(name, s3d.rect(width, thickness), height, both=True)
    return panel
