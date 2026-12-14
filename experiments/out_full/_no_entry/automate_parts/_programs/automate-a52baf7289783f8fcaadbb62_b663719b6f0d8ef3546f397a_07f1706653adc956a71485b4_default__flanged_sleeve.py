import math

import sand3d as s3d


def flanged_sleeve_alone():
    b0 = flanged_sleeve_body()
    return s3d.assembly("flanged_sleeve_alone", b0)


def flanged_sleeve_body():
    return s3d.group(
        "flanged_sleeve_body",
        s3d.transform(flanged_sleeve("flanged_sleeve"), x=0, y=0, z=57.21, rx=0, ry=0, rz=0),
    )


def flanged_sleeve(
    name,
    flange_d=63.5,
    flange_t=9.52,
    bore_d=38.1,
    body_d=50.8,
    body_l=72.39,
    shoulder_r=5.08,
    height=114.42,
    bore_depth=95.25,
):
    top = height / 2
    upper_shoulder = top - flange_t
    lower_shoulder = upper_shoulder - body_l - 2 * shoulder_r
    bottom_flange = lower_shoulder - flange_t
    radius = body_d / 2
    rim = flange_d / 2
    profile = s3d.poly(
        [
            (0, -top),
            s3d.spline(
                [
                    (0, -top),
                    (radius / 2, -top + (bottom_flange + top) * 0.134),
                    (radius, bottom_flange),
                ],
                tangents=((1, 0), (0, 1)),
            ),
            (rim, bottom_flange),
            (rim, lower_shoulder),
            (radius + shoulder_r, lower_shoulder),
            s3d.arc(
                center=(radius + shoulder_r, lower_shoulder + shoulder_r),
                r=shoulder_r,
                start=270,
                end=180,
            ),
            (radius, upper_shoulder - shoulder_r),
            s3d.arc(
                center=(radius + shoulder_r, upper_shoulder - shoulder_r),
                r=shoulder_r,
                start=180,
                end=90,
            ),
            (rim, upper_shoulder),
            (rim, top),
            (0, top),
        ]
    )
    part = s3d.revolve(name, profile)
    return blind_bore(part, bore_d, bore_depth)


def blind_bore(part, diameter, depth):
    return s3d.hole(part, diameter, depth=depth, on=part.face("top"))
