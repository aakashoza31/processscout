import math

import sand3d as s3d


def threaded_roller_alone():
    b0 = threaded_roller_body()
    return s3d.assembly("threaded_roller_alone", b0)


def threaded_roller_body():
    return s3d.group(
        "threaded_roller_body",
        s3d.transform(threaded_roller("threaded_roller"), x=0, y=0, z=10.73, rx=0, ry=0, rz=0),
    )


def threaded_roller(
    name,
    length=50.8,
    outer_d=21.34,
    bore_d=15.8,
    waist_l=11.1,
    pitch=1.814,
    end_d=16.35,
    taper_d=20.21,
    taper_angle=1.78,
    end_angle=46.78,
):
    end_l = (length - waist_l) / 2
    body = s3d.extrude(name, s3d.circle(outer_d), waist_l, both=True)
    left = s3d.at(s3d.thread("left_thread", outer_d, end_l, pitch), z=-length / 2)
    right = s3d.at(s3d.thread("right_thread", outer_d, end_l, pitch), z=waist_l / 2)
    s3d.join(body, left, right)
    bevel_l = (taper_d - end_d) / (2 * math.tan(math.radians(end_angle)))
    taper_l = (outer_d - taper_d) / (2 * math.tan(math.radians(taper_angle)))
    profile = [
        (0, -length / 2),
        (end_d / 2, -length / 2),
        (taper_d / 2, -length / 2 + bevel_l),
        (outer_d / 2, -length / 2 + bevel_l + taper_l),
        (outer_d / 2, length / 2 - bevel_l - taper_l),
        (taper_d / 2, length / 2 - bevel_l),
        (end_d / 2, length / 2),
        (0, length / 2),
    ]
    envelope = s3d.revolve("envelope", s3d.poly(profile))
    s3d.intersect(body, envelope)
    s3d.hole(body, bore_d)
    return s3d.at(body, ry=90)
