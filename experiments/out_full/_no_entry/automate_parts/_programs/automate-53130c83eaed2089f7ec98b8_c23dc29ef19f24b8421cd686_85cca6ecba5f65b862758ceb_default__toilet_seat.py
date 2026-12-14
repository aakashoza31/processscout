import math

import sand3d as s3d


def toilet_seat_alone():
    b0 = toilet_seat_body()
    return s3d.assembly("toilet_seat_alone", b0)


def toilet_seat_body():
    return s3d.group(
        "toilet_seat_body",
        s3d.transform(toilet_seat("toilet_seat"), x=0, y=0, z=12.5, rx=0, ry=0, rz=0),
    )


def toilet_seat(name, w=484.93, d=365.03, t=25):
    r = d / 2
    rear = -w / 2
    shoulder = rear + w * 0.30
    profile = s3d.poly(
        [
            (rear, -d * 0.27),
            (rear + w * 0.045, -d * 0.27),
            (rear + w * 0.058, -d * 0.39),
            (shoulder, -d * 0.46),
            s3d.arc(center=(w / 2 - r, 0), r=r, start=-90, end=90),
            (shoulder, d * 0.46),
            (rear + w * 0.058, d * 0.39),
            (rear + w * 0.045, d * 0.27),
            (rear, d * 0.27),
        ]
    )
    seat = s3d.extrude(name, profile, t, both=True)
    s3d.hole(seat, 7, on=s3d.Frame((-237.47, 0, -4.93), normal=(0, 1, 0)))
    s3d.soften(seat, 2)
    return seat
