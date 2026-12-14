import math

import sand3d as s3d


def cheek_plate_alone():
    b0 = cheek_plate_body()
    return s3d.assembly("cheek_plate_alone", b0)


def cheek_plate_body():
    return s3d.group(
        "cheek_plate_body",
        s3d.transform(cheek_plate("cheek_plate"), x=0, y=0, z=19.05, rx=0, ry=0, rz=0),
    )


def cheek_plate(
    name,
    w=53.34,
    t=6.35,
    h=38.1,
    bore_d=6.35,
    shaft_d=27.94,
    cx=12.7,
    cz=5.08,
    arc_angle=160,
    notch_x=-7.62,
):
    r = shaft_d / 2
    a = 90 - arc_angle
    notch = t / math.sqrt(2)
    profile = s3d.poly(
        [
            (-w / 2, 0),
            (-16.51, 0),
            (-16.51, -t),
            (-1.27, -t),
            (-1.27, -h / 2),
            (cx + r * math.cos(math.radians(a)), cz + r * math.sin(math.radians(a))),
            s3d.arc(center=(cx, cz), r=r, start=a, end=90),
            (notch_x, h / 2),
            (notch_x + notch, h / 2 - notch),
            (notch_x, h / 2 - 2 * notch),
            (notch_x - notch, h / 2 - notch),
        ]
    )
    plate = s3d.extrude(name, profile, t, both=True)
    plate = pin_bore(plate, bore_d, cx, cz)
    return s3d.at(plate, rx=90)


def pin_bore(plate, d, x, z):
    return s3d.hole(plate, d, on=(x, z))
