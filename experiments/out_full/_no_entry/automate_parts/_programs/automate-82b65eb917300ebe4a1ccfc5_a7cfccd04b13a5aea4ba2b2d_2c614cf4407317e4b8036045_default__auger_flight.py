import math

import sand3d as s3d


def auger_flight_alone():
    b0 = auger_flight_body()
    return s3d.assembly("auger_flight_alone", b0)


def auger_flight_body():
    return s3d.group(
        "auger_flight_body",
        s3d.transform(auger_flight("auger_flight"), x=0, y=0, z=3.81, rx=0, ry=0, rz=0),
    )


def auger_flight(
    name,
    w=24.55,
    d=21.26,
    h=7.62,
    shaft_d=49.09,
    upper_bore_d=78.96,
    upper_x=-17.08,
    upper_y=-37.03,
):
    lower = flight_layer(name, w, d, h / 2, shaft_d)
    lower = s3d.hole(lower, shaft_d, on=s3d.Frame((0, -d * 1.5, h / 2)), depth=h / 2)
    upper = flight_layer("upper", w, d, h / 2, shaft_d)
    upper = s3d.hole(upper, upper_bore_d, on=s3d.Frame((upper_x, upper_y, h / 2)), depth=h / 2)
    upper = s3d.transform(upper, z=h / 2)
    return s3d.transform(s3d.join(lower, upper), z=-h / 2)


def flight_layer(name, width, depth, height, diameter):
    left = s3d.at(s3d.extrude(name, s3d.circle(diameter), height), x=-width / 2, y=-depth / 2)
    right = s3d.transform(s3d.copy(left), mirror="x")
    return s3d.intersect(left, right)
