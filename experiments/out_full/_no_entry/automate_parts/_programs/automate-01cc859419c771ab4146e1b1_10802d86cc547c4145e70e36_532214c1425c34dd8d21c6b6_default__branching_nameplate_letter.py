import math

import sand3d as s3d


def branching_nameplate_letter_alone():
    b0 = branching_nameplate_letter_body()
    return s3d.assembly("branching_nameplate_letter_alone", b0)


def branching_nameplate_letter_body():
    return s3d.group(
        "branching_nameplate_letter_body",
        s3d.transform(
            branching_nameplate_letter("branching_nameplate_letter"),
            x=0,
            y=0,
            z=2.54,
            rx=0,
            ry=0,
            rz=0,
        ),
    )


def branching_nameplate_letter(
    name,
    w=14.91,
    h=23.25,
    t=5.08,
    branch_inner=3.33,
    notch_x=0.34,
    notch_y=3.66,
    tip_drop=0.40,
    shoulder_x=2.18,
    shoulder_y=0.52,
    stem_y=-7.68,
):
    outline = s3d.poly(
        [
            (-w / 2, h / 2),
            (-branch_inner, h / 2),
            (notch_x, notch_y),
            (branch_inner, h / 2 - tip_drop),
            (w / 2, h / 2 - tip_drop),
            (shoulder_x, shoulder_y),
            s3d.spline(
                [
                    (shoulder_x, shoulder_y),
                    (0.80, -3.44),
                    (-2.29, -8.77),
                    (-5.91, -h / 2),
                    (-6.82, -11.51),
                    (-7.22, -10.61),
                    (-7.22, -9.57),
                    (-6.88, stem_y),
                ]
            ),
            (-5.22, stem_y),
            s3d.spline(
                [(-5.22, stem_y), (-2.92, -5.50), (-1.43, -2.75), (-1.09, -1.15), (-1.38, 0)]
            ),
        ]
    )
    return s3d.extrude(name, outline, t, both=True)
