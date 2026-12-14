import math

import sand3d as s3d


def cutting_blade_alone():
    b0 = cutting_blade_body()
    return s3d.assembly("cutting_blade_alone", b0)


def cutting_blade_body():
    return s3d.group(
        "cutting_blade_body",
        s3d.transform(cutting_blade("cutting_blade"), x=0, y=0, z=0.19, rx=0, ry=0, rz=0),
    )


def cutting_blade(name, w=18.3, h=35.85, t=0.38):
    # Outline stations include the two small projecting ends of the cutting edge.
    outline = s3d.poly(
        [
            (-w / 2, h / 2),
            (-8.72, 18.0 - 0.075),
            (-8.05, 16.65),
            (-7.45, 16.9),
            s3d.arc(center=(7.33, 68.7), r=107.75 / 2, start=254.07, end=271.94),
            (w / 2, -16.45),
            (8.58, -16.65),
            (w / 2, -h / 2),
            (7.45, -14.8),
            (-6.5, 11.95),
            (-7.25, 13.2),
            (-w / 2, h / 2),
        ]
    )
    blade = s3d.extrude(name, outline, t, both=True)
    return blade_opening(blade, t)


def blade_opening(blade, t):
    # Measured tangent stations of the relief and its two edge-break notches.
    profile = s3d.poly(
        [
            s3d.arc(center=(-2.32, 10.96), r=2.11 / 2, start=86, end=216),
            (-1.52, 7.2),
            (-1.82, 6.2),
            (-0.48, 3.65),
            (-0.28, 2.35),
            (5 - 1.96 / 2 * 0.88, -5.76 - 1.96 / 2 * 0.475),
            s3d.arc(center=(5, -5.76), r=1.96 / 2, start=208.36, end=360),
            (5.98, 10.48),
            s3d.arc(center=(4.925, 10.48), r=2.11 / 2, start=0, end=86),
            (-2.32 + 0.074, 12.012),
        ]
    )
    return s3d.pocket(blade, profile, on=blade.face("top"), depth=t * 2)
