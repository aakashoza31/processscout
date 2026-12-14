import math

import sand3d as s3d


def right_clamp_lug_alone():
    b0 = right_clamp_lug_body()
    return s3d.assembly("right_clamp_lug_alone", b0)


def right_clamp_lug_body():
    return s3d.group(
        "right_clamp_lug_body",
        s3d.transform(right_clamp_lug("right_clamp_lug"), x=0, y=0, z=8.38, rx=0, ry=0, rz=0),
    )


def right_clamp_lug(
    name,
    length=75,
    width=32.54,
    height=16.76,
    thickness=0.5,
    curl_d=11,
    bend_d=100,
    curl_y=-10.77,
    curl_z=2.88,
    bend_y=33.91,
    bend_z=38.29,
    curl_angle=220,
    bend_angle=20,
    start_angle=49,
):
    profile = lug_section(
        curl_y,
        curl_z,
        bend_y,
        bend_z,
        curl_d / 2,
        bend_d / 2,
        thickness,
        start_angle,
        curl_angle,
        bend_angle,
    )
    return s3d.extrude(
        name, profile, length, both=True, on=s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1))
    )


def lug_section(cy, cz, by, bz, cr, br, t, start, curl_sweep, bend_sweep):
    return s3d.poly(
        [
            s3d.arc(center=(cy, cz), r=cr, start=start + curl_sweep, end=start),
            s3d.arc(center=(by, bz), r=br - t, start=start + 180, end=start + 180 + bend_sweep),
            s3d.arc(center=(by, bz), r=br, start=start + 180 + bend_sweep, end=start + 180),
            s3d.arc(center=(cy, cz), r=cr - t, start=start, end=start + curl_sweep),
        ]
    )
