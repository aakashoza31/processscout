import math

import sand3d as s3d


def upper_clamp_jaw_alone():
    b0 = upper_clamp_jaw_body()
    return s3d.assembly("upper_clamp_jaw_alone", b0)


def upper_clamp_jaw_body():
    return s3d.group(
        "upper_clamp_jaw_body",
        s3d.transform(upper_clamp_jaw("upper_clamp_jaw"), x=0, y=0, z=44.48, rx=0, ry=0, rz=0),
    )


def upper_clamp_jaw(name, width=35, depth=121.09, height=88.96, edge_radius=5):
    profile = jaw_outline(depth, height, width, edge_radius)
    jaw = s3d.extrude(name, profile, width, both=True)
    jaw = round_rims(jaw, edge_radius)
    return s3d.at(jaw, rx=90, rz=90, z=-height / 2)


def jaw_outline(depth, height, width, radius):
    y0 = -depth / 2
    bottom = height - width
    tip = (depth / 2 - radius, radius / 2)
    return s3d.poly(
        [
            (y0, bottom + radius),
            (y0, height - radius),
            s3d.tangent_arc((y0 + radius, height)),
            s3d.spline(
                [
                    (y0 + radius, height),
                    (-depth / 4, height - radius / 2),
                    (0, height - 1.5 * radius),
                    (depth / 4, height * 0.73),
                    (depth * 0.43, height * 0.40),
                    (depth / 2 - 2, height * 0.16),
                    tip,
                ]
            ),
            s3d.spline(
                [
                    tip,
                    (depth * 0.34, height * 0.09),
                    (depth * 0.27, height * 0.16),
                    (depth * 0.18, height * 0.42),
                    (depth * 0.12, height * 0.51),
                    (0, height * 0.64),
                    (-depth / 4, height * 0.68),
                    (y0 + 2 * radius, bottom),
                ]
            ),
            (y0 + radius, bottom),
            s3d.tangent_arc((y0, bottom + radius)),
        ]
    )


def round_rims(jaw, radius):
    return s3d.fillet(jaw, radius, edges="top bottom")
