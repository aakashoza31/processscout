import math

import sand3d as s3d


def headband_alone():
    b0 = headband_body()
    return s3d.assembly("headband_alone", b0)


def headband_body():
    return s3d.group(
        "headband_body",
        s3d.transform(headband("headband"), x=0, y=0, z=45.12, rx=0, ry=0, rz=0),
    )


def headband(
    name,
    width=33.45,
    inner_d=152.4,
    outer_d=175.54,
    channel_inner=159.7,
    channel_outer=164.15,
    channel_width=25.4,
    arc_angle=140,
    axis_z=-48.01,
):
    band = s3d.revolve(
        name,
        [
            (inner_d / 2, -width / 2),
            (outer_d / 2, -width / 2),
            (outer_d / 2, width / 2),
            (inner_d / 2, width / 2),
        ],
        angle=arc_angle,
    )
    groove = s3d.revolve(
        "channel",
        [
            (channel_inner / 2, -channel_width / 2),
            (channel_outer / 2, -channel_width / 2),
            (channel_outer / 2, channel_width / 2),
            (channel_inner / 2, channel_width / 2),
        ],
        angle=arc_angle,
    )
    band = s3d.cut(band, groove)
    band = s3d.at(band, rz=(180 - arc_angle) / 2)
    return s3d.transform(band, rx=90, z=axis_z)
