import math

import sand3d as s3d


def mounting_bracket_alone():
    b0 = mounting_bracket_body()
    return s3d.assembly("mounting_bracket_alone", b0)


def mounting_bracket_body():
    return s3d.group(
        "mounting_bracket_body",
        s3d.transform(mounting_bracket("mounting_bracket"), x=0, y=0, z=89.88, rx=0, ry=0, rz=0),
    )


def mounting_bracket(name, width=200.09, depth=50, height=179.75):
    x_left = -width / 2
    x_right = width / 2
    z_bottom = -height / 2
    z_top = height / 2
    web_left = -79.12
    web_right = 80.41
    lower_top = -70.07
    lower_web = -70.51
    upper_web = 30.51
    upper_bottom = 29.6
    outline = s3d.poly(
        [
            (x_left, z_bottom),
            (x_right, z_bottom),
            (x_right, lower_top),
            (web_right, lower_top),
            (web_right, upper_web),
            (x_right, upper_web),
            (x_right, z_top),
            (x_left, z_top),
            (x_left, upper_bottom),
            (web_left, upper_bottom),
            (web_left, lower_web),
            (x_left, lower_web),
        ]
    )
    body = s3d.extrude(name, outline, depth, both=True)
    return s3d.at(body, rx=90)
