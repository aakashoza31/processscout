import math

import sand3d as s3d


def support_bracket_alone():
    b0 = support_bracket_body()
    return s3d.assembly("support_bracket_alone", b0)


def support_bracket_body():
    return s3d.group(
        "support_bracket_body",
        s3d.transform(support_bracket("support_bracket"), x=0, y=0, z=228.6, rx=0, ry=0, rz=0),
    )


def support_bracket(name, width=609.6, depth=476.25, height=457.2, t=19.05):
    rail = s3d.extrude("rail", s3d.rect(width, t), t, both=True)
    rail = s3d.at(rail, y=-depth / 2 + t / 2, z=-height / 2 + t / 2)
    base = s3d.extrude("base", s3d.rect(t, depth), t, both=True)
    base = s3d.at(base, z=-height / 2 + t / 2)
    upright = s3d.extrude("upright", s3d.rect(t, t), height, both=True)
    upright = s3d.at(upright, y=depth / 2 - t / 2)
    s3d.join(rail, base, upright)
    return rail
