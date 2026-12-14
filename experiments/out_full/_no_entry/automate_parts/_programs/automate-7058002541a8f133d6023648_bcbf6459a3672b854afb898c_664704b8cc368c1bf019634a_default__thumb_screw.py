import math

import sand3d as s3d


def thumb_screw_alone():
    b0 = thumb_screw_body()
    return s3d.assembly("thumb_screw_alone", b0)


def thumb_screw_body():
    return s3d.group(
        "thumb_screw_body",
        s3d.transform(thumb_screw("thumb_screw"), x=0, y=0, z=14.5, rx=0, ry=0, rz=0),
    )


def thumb_screw(
    name,
    body_d=26,
    height=29,
    shank_d=11.2,
    bore_d=6.2,
    crown_r=30,
    edge_r=2,
    blend_r=0.4,
    chamber_depth=5,
    counterbore_d=8.2,
    counterbore_depth=8,
    seat_d=4.2,
    seat_top=6.3,
    seat_length=0.8,
):
    bottom = -height / 2
    top = height / 2
    low = top + crown_r - 9
    high = bottom
    r = body_d / 2 - edge_r
    dz = math.sqrt((crown_r - edge_r) ** 2 - r * r)
    a = math.degrees(math.atan2(dz, r))
    nr = shank_d / 2 + blend_r
    nz = low - math.sqrt((crown_r + blend_r) ** 2 - nr * nr)
    na = math.degrees(math.atan2(low - nz, nr))
    ca = math.degrees(math.asin((top - high) / crown_r))
    p = s3d.poly(
        [
            (0, bottom),
            (shank_d / 2 - blend_r, bottom),
            s3d.arc(center=(shank_d / 2 - blend_r, bottom + blend_r), r=blend_r, start=-90, end=0),
            (shank_d / 2, nz),
            s3d.arc(center=(nr, nz), r=blend_r, start=180, end=180 - na),
            s3d.arc(center=(0, low), r=crown_r, start=-na, end=-a),
            s3d.arc(center=(r, low - dz), r=edge_r, start=-a, end=0),
            (body_d / 2, high + dz),
            s3d.arc(center=(r, high + dz), r=edge_r, start=0, end=a),
            s3d.arc(center=(0, high), r=crown_r, start=a, end=ca),
            (0, top),
        ]
    )
    part = s3d.revolve(name, p)
    s3d.hole(
        part,
        bore_d,
        on=s3d.Frame((0, 0, bottom), normal=(0, 0, -1)),
        depth=height - chamber_depth,
        cbore=(counterbore_d, counterbore_depth),
    )
    return annular_seat(part, bore_d, seat_d, shank_d, seat_top, seat_length)


def annular_seat(part, bore_d, seat_d, shank_d, top, length):
    bevel = (bore_d - seat_d) / 2
    base = top - length - bevel
    profile = s3d.poly(
        [
            (bore_d / 2, base),
            (seat_d / 2, top - length),
            (seat_d / 2, top),
            (shank_d / 2, top),
            (shank_d / 2, base),
        ]
    )
    lip = s3d.revolve("seat", profile)
    return s3d.join(part, lip)
