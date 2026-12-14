import math

import sand3d as s3d


def curved_panel_alone():
    b0 = curved_panel_body()
    return s3d.assembly("curved_panel_alone", b0)


def curved_panel_body():
    return s3d.group(
        "curved_panel_body",
        s3d.transform(curved_panel("curved_panel"), x=0, y=0, z=13.84, rx=0, ry=0, rz=0),
    )


def curved_panel(name, thickness=5, span=60.21, height=27.67, samples=16):
    outline = panel_outline(span - thickness, height)
    panel = rounded_outline(name, outline, thickness, samples)
    return s3d.at(panel, ry=90, y=-thickness / 2)


def rounded_outline(name, outline, thickness, samples):
    sections = []
    for i in range(samples + 1):
        angle = math.radians(90 * i / samples)
        inset = thickness * (1 - math.sin(angle))
        z = thickness * (0.5 - math.cos(angle))
        sections.append(s3d.at(s3d.offset(outline, -inset), z=z))
    return s3d.loft(name, *sections)


def panel_outline(span, height):
    return s3d.poly(
        [
            (0, -span / 2),
            s3d.spline(
                [
                    (0, -span / 2),
                    (-height * 0.26, -span * 0.36),
                    (-height * 0.45, 0),
                    (-height / 2, span / 2),
                ],
                tangents=((-1, 0), (0, 1)),
            ),
            (height / 2, span * 0.28),
            s3d.spline(
                [
                    (height / 2, span * 0.28),
                    (height * 0.44, -span * 0.05),
                    (height * 0.28, -span * 0.37),
                    (0, -span / 2),
                ],
                tangents=((0, -1), (-1, 0)),
            ),
        ]
    )
