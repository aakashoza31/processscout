import math

import sand3d as s3d


def threaded_adapter_alone():
    b0 = threaded_adapter_body()
    return s3d.assembly("threaded_adapter_alone", b0)


def threaded_adapter_body():
    return s3d.group(
        "threaded_adapter_body",
        s3d.transform(threaded_adapter("threaded_adapter"), x=0, y=0, z=10.04, rx=0, ry=0, rz=0),
    )


def threaded_adapter(
    name,
    length=13.1,
    outer_d=19.8,
    bore_d=12.3,
    stem_d=16.9,
    groove_d=14.25,
    tilt=3,
    groove_width=1.4,
    flange_width=3.1,
    nose_length=1.1,
    edge=0.2,
):
    left = -length / 2
    right = length / 2
    shoulder = left + 2 + groove_width + flange_width
    r = outer_d / 2
    a = stem_d / 2
    b = bore_d / 2
    points = [
        (0, left),
        (r - 0.5, left),
        (r, left + 0.5),
        (r, left + 2),
        (groove_d / 2, left + 2),
        (groove_d / 2, left + 2 + groove_width),
        (r - edge, left + 2 + groove_width),
        (r, left + 2 + groove_width + edge),
        (r, shoulder),
        (a, shoulder),
        (a, 0.9),
        (a - edge, 1.1),
        (a, 1.3),
        (a, 4.3),
        (8.8, 4.3),
        (a, 5.05),
        (8.42, 5.45),
        (7.73, right),
        (0, right),
    ]
    ob = s3d.revolve(name, points)
    ob = adapter_bore(ob, bore_d, length, 0.5)
    return s3d.at(ob, ry=90 + tilt, x=-0.01, z=-0.16)


def adapter_bore(ob, diameter, length, entry):
    return s3d.hole(
        ob,
        diameter,
        on=s3d.Frame((0, 0, -length / 2), normal=(0, 0, -1)),
        csk=(diameter + entry * 2 * math.tan(math.radians(30)), 60),
    )
