import math

import sand3d as s3d


def bearing_bracket_alone():
    b0 = bearing_bracket_body()
    return s3d.assembly("bearing_bracket_alone", b0)


def bearing_bracket_body():
    return s3d.group(
        "bearing_bracket_body",
        s3d.transform(bearing_bracket("bearing_bracket"), x=0, y=0, z=35, rx=0, ry=0, rz=0),
    )


def bearing_bracket(name, width=100, depth=19, height=70, bore=58, outer=70, foot=9, root_radius=6):
    radius = outer / 2
    bottom = -height / 2
    ledge = bottom + foot
    shoulder = ledge + root_radius
    outline = s3d.poly(
        [
            (radius, 0),
            s3d.arc(center=(0, 0), r=radius, start=0, end=180),
            (-radius, shoulder),
            s3d.tangent_arc((-radius - root_radius, ledge)),
            (-width / 2, ledge),
            (-width / 2, bottom),
            (width / 2, bottom),
            (width / 2, ledge),
            (radius + root_radius, ledge),
            s3d.tangent_arc((radius, shoulder)),
            (radius, 0),
        ]
    )
    bracket = s3d.extrude(name, outline, depth, both=True)
    bracket = bearing_bore(bracket, bore)
    return s3d.at(bracket, rx=90)


def bearing_bore(bracket, diameter):
    return s3d.hole(bracket, diameter)
