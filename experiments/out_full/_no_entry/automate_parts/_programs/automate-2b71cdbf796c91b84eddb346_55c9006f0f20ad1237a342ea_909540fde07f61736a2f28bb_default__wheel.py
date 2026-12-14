import math

import sand3d as s3d


def wheel_alone():
    b0 = wheel_body()
    return s3d.assembly("wheel_alone", b0)


def wheel_body():
    return s3d.group(
        "wheel_body",
        s3d.transform(wheel("wheel"), x=0, y=0, z=13.74, rx=0, ry=0, rz=0),
    )


def wheel(
    name,
    outer_d=25.4,
    width=12.7,
    round_r=3.81,
    opening_d=13.33,
    hub_d=5.71,
    bore_d=3.17,
    web_depth=11.11,
    bevel_d=19.05,
):
    r = outer_d / 2
    shoulder = r - round_r
    half = width / 2
    front = web_depth - half
    bevel_inner = bevel_d / 2 - (half - front)
    profile = s3d.poly(
        [
            (0, -half),
            (shoulder, -half),
            s3d.arc(center=(shoulder, -half + round_r), r=round_r, start=270, end=360),
            (r, half - round_r),
            s3d.arc(center=(shoulder, half - round_r), r=round_r, start=0, end=90),
            (bevel_inner, front),
            (0, front),
        ]
    )
    result = s3d.revolve(name, profile)
    spoke_windows(result, opening_d / 2, hub_d / 2, width, bore_d / 2)
    s3d.hole(result, bore_d)
    return s3d.transform(s3d.at(result, rx=-90), mirror="z")


def spoke_windows(web, outer_r, inner_r, depth, edge):
    oa = math.degrees(math.asin(edge / outer_r))
    ia = math.degrees(math.asin(edge / inner_r))
    outline = s3d.poly(
        [
            s3d.arc(center=(0, 0), r=outer_r, start=90 + oa, end=180 - oa),
            (-math.sqrt(inner_r * inner_r - edge * edge), edge),
            s3d.arc(center=(0, 0), r=inner_r, start=180 - ia, end=90 + ia),
            (-edge, math.sqrt(outer_r * outer_r - edge * edge)),
        ]
    )
    s3d.pocket(web, outline, depth=depth, on=s3d.ring(5, 0, on=s3d.bbox(web, "+Z")))
