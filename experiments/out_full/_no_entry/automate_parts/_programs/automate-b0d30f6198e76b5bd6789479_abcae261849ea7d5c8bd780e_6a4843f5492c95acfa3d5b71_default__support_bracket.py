import math

import sand3d as s3d


def support_bracket_alone():
    b0 = support_bracket_body()
    return s3d.assembly("support_bracket_alone", b0)


def support_bracket_body():
    return s3d.group(
        "support_bracket_body",
        s3d.transform(support_bracket("support_bracket"), x=0, y=0, z=295, rx=0, ry=0, rz=0),
    )


def support_bracket(
    name,
    width=300,
    depth=288,
    height=590,
    web_width=197,
    web_depth=88,
    top_depth=233,
    top_thickness=90,
    foot_thickness=50,
):
    web = s3d.at(
        s3d.extrude(name, s3d.rect(web_width, web_depth), height),
        y=(depth - web_depth) / 2,
        z=-height / 2,
    )
    top = s3d.at(
        s3d.extrude("top_flange", s3d.rect(web_width, top_depth), top_thickness),
        y=(depth - top_depth) / 2,
        z=height / 2 - top_thickness,
    )
    foot_depth = depth - web_depth
    bottom = s3d.at(
        s3d.extrude("bottom_flange", s3d.rect(width, foot_depth), foot_thickness),
        y=-web_depth / 2,
        z=-height / 2,
    )
    return s3d.join(web, top, bottom)
