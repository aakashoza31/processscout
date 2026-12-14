import math

import sand3d as s3d


def vent_panel_alone():
    b0 = vent_panel_body()
    return s3d.assembly("vent_panel_alone", b0)


def vent_panel_body():
    return s3d.group(
        "vent_panel_body",
        s3d.transform(vent_panel("vent_panel"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def vent_panel(name, width=30, depth=10, height=20):
    panel = s3d.extrude(name, s3d.rect(width, depth), height, both=True)
    opening_width = 12.97 - (-13.3)
    upper_height = 7.22 - 3.53
    lower_height = 0.9 - (-7.69)
    upper_z = (3.53 + 7.22) / 2
    lower_z = (-7.69 + 0.9) / 2
    opening_depth = depth + 2
    upper_tool = s3d.at(
        s3d.extrude(
            "upper_opening", s3d.rect(opening_width, opening_depth), upper_height, both=True
        ),
        x=(12.97 - 13.3) / 2,
        z=upper_z,
    )
    lower_tool = s3d.at(
        s3d.extrude(
            "lower_opening", s3d.rect(opening_width, opening_depth), lower_height, both=True
        ),
        x=(12.97 - 13.3) / 2,
        z=lower_z,
    )
    return s3d.cut(panel, upper_tool, lower_tool)
