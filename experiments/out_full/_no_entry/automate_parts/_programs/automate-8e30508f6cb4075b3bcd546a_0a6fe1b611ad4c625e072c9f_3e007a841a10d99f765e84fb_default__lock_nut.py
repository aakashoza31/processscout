import math

import sand3d as s3d


def lock_nut_alone():
    b0 = lock_nut_body()
    return s3d.assembly("lock_nut_alone", b0)


def lock_nut_body():
    return s3d.group(
        "lock_nut_body",
        s3d.transform(lock_nut("lock_nut"), x=0, y=0, z=4.04, rx=0, ry=0, rz=0),
    )


def lock_nut(
    name,
    across_corners=16.5,
    body_h=6.35,
    bore_d=9.53,
    collar_d=13.06,
    collar_h=1.47,
    rim_radius=1.78,
    total_h=8.09,
):
    bottom = -total_h / 2
    shoulder = bottom + body_h
    body = s3d.at(s3d.extrude(name, s3d.polygon(6, across_corners), body_h), z=bottom)
    collar = make_collar(collar_d, bore_d, collar_h, rim_radius)
    return s3d.join(body, s3d.at(collar, z=shoulder))


def make_collar(d, bore_d, h, r):
    outer = d / 2
    inner = bore_d / 2
    end_angle = 180 + math.degrees(math.asin((r - h) / r))
    end_r = outer - math.sqrt(r * r - (r - h) ** 2)
    profile = s3d.poly(
        [
            (inner, 0),
            (outer, 0),
            s3d.arc(center=(outer, r), r=r, start=270, end=end_angle),
            (inner, h),
        ]
    )
    return s3d.revolve("collar", profile)
