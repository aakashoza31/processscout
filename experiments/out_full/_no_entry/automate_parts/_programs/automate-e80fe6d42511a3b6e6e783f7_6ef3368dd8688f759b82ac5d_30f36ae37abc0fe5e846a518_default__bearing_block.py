import math

import sand3d as s3d


def bearing_block_alone():
    b0 = bearing_block_body()
    return s3d.assembly("bearing_block_alone", b0)


def bearing_block_body():
    return s3d.group(
        "bearing_block_body",
        s3d.transform(bearing_block("bearing_block"), x=0, y=0, z=21.54, rx=0, ry=0, rz=0),
    )


def bearing_block(name, width=38.1, length=76.2, height=43.08):
    # Surveyed longitudinal roof stations (y,z), in millimetres in the
    # box-centred frame; the freeform face is a smooth spline through these.
    roof_stations = [
        (-38.1, 9.36),
        (-31.73, 12.54),
        (-27.99, 12.54),
        (-24.25, 11.42),
        (-20.5, 9.36),
        (-16.76, 7.3),
        (-13.76, 6.92),
        (-10.2, 9.17),
        (-6.46, 13.29),
        (-2.52, 17.41),
        (1.22, 19.47),
        (4.96, 20.6),
        (12.45, 20.41),
        (19.94, 18.73),
        (27.43, 16.48),
        (34.92, 13.67),
        (38.1, 12.54),
    ]
    roof = [(y * length / 76.2, z * height / 43.08) for y, z in reversed(roof_stations)]
    profile = s3d.poly(
        [(-length / 2, -height / 2), (length / 2, -height / 2), roof[0], s3d.spline(roof)]
    )
    return s3d.transform(s3d.extrude(name, profile, width, both=True), rx=90, rz=90)
