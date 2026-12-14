import math

import sand3d as s3d


def center_spacer_alone():
    b0 = center_spacer_body()
    return s3d.assembly("center_spacer_alone", b0)


def center_spacer_body():
    return s3d.group(
        "center_spacer_body",
        s3d.transform(center_spacer("center_spacer"), x=0, y=0, z=7, rx=0, ry=0, rz=0),
    )


def center_spacer(name, length=42, width=25, height=14, step_width=14, step_height=2):
    base_height = height - step_height
    base = s3d.at(
        s3d.extrude(name + "_base", s3d.rect(length, width), base_height, both=True),
        z=-step_height / 2,
    )
    raised = s3d.at(
        s3d.extrude(name + "_raised", s3d.rect(step_width, width), step_height, both=True),
        z=height / 2 - step_height / 2,
    )
    return s3d.join(base, raised)
