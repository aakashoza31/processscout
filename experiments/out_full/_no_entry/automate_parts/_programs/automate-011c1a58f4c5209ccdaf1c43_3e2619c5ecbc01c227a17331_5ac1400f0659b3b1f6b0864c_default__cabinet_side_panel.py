import math

import sand3d as s3d


def cabinet_side_panel_alone():
    b0 = cabinet_side_panel_body()
    return s3d.assembly("cabinet_side_panel_alone", b0)


def cabinet_side_panel_body():
    return s3d.group(
        "cabinet_side_panel_body",
        s3d.transform(
            cabinet_side_panel("cabinet_side_panel"), x=0, y=0, z=444.5, rx=0, ry=0, rz=0
        ),
    )


def cabinet_side_panel(name, thickness=15.88, depth=571.5, height=889):
    step_y = depth / 12
    step_z = height / 10
    outline = [
        (-depth / 2, -height / 2),
        (-depth / 2 + step_y, -height / 2),
        (-depth / 2 + step_y, -height / 2 + step_z),
        (-depth / 2, -height / 2 + step_z),
        (-depth / 2, height / 2),
        (depth / 2, height / 2),
        (depth / 2, -height / 2),
    ]
    panel = s3d.extrude(name, s3d.poly(outline), thickness, both=True)
    panel = s3d.at(panel, rx=90, rz=90)
    drill_holes(panel, depth, height)
    return panel


def drill_holes(panel, depth, height):
    positions = s3d.grid(
        1,
        5,
        py=height / 7,
        on=s3d.bbox(panel, "+X").move(y=-depth / 2 + 25, z=-height / 2 + height / 4),
    )
    s3d.hole(panel, 2, on=positions)
