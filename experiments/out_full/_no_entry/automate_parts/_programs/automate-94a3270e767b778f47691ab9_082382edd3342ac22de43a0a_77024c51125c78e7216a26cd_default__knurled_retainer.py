import math

import sand3d as s3d


def knurled_retainer_alone():
    b0 = knurled_retainer_body()
    return s3d.assembly("knurled_retainer_alone", b0)


def knurled_retainer_body():
    return s3d.group(
        "knurled_retainer_body",
        s3d.transform(knurled_retainer("knurled_retainer"), x=0, y=0, z=2.78, rx=0, ry=0, rz=0),
    )


def knurled_retainer(
    name,
    d=5.56,
    length=3.8,
    bore_d=2.35,
    major_d=3,
    pitch=0.5,
    land_d=5.31,
    neck_d=5.16,
    end_d=5.05,
    flange=0.25,
    relief=0.57,
):
    low = -length / 2
    high = length / 2
    groove_low = -0.12
    groove_high = groove_low + relief
    profile = s3d.poly(
        [
            (0, low),
            (neck_d / 2, low),
            (end_d / 2, low + (neck_d - end_d) / 2),
            (end_d / 2, low + relief),
            (land_d / 2, low + relief + (land_d - end_d) / 2),
            (land_d / 2, groove_low),
            (neck_d / 2, groove_low),
            (neck_d / 2, groove_high),
            (land_d / 2, groove_high),
            (land_d / 2, high - flange),
            (d / 2, high - flange),
            (d / 2, high),
            (0, high),
        ]
    )
    part = s3d.revolve(name, profile)
    part = threaded_bore(part, bore_d, major_d, length, pitch)
    part = knurl_band(part, land_d, low + relief, groove_low, pitch)
    part = knurl_band(part, land_d, groove_high, high - flange, pitch)
    return s3d.at(part, rx=-90)


def threaded_bore(part, bore_d, major_d, length, pitch):
    s3d.hole(part, bore_d, csk=(major_d + 0.1, 90))
    tool = s3d.at(
        s3d.thread("internal_thread", major_d, length + pitch * 2, pitch), z=-length / 2 - pitch
    )
    return s3d.cut(part, tool)


def knurl_band(part, diameter, start, end, pitch):
    tool = s3d.extrude(
        "knurl_groove",
        s3d.poly(
            [
                (-pitch / 4, diameter / 2 + pitch),
                (pitch / 4, diameter / 2 + pitch),
                (0, diameter / 2 - pitch / 4),
            ]
        ),
        end - start,
        twist=15,
    )
    tool = s3d.at(tool, z=start, on=s3d.ring(36, 0))
    return s3d.cut(part, tool)
