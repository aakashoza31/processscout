import math

import sand3d as s3d


def teal_elbow_fitting_alone():
    b0 = teal_elbow_fitting_body()
    return s3d.assembly("teal_elbow_fitting_alone", b0)


def teal_elbow_fitting_body():
    return s3d.group(
        "teal_elbow_fitting_body",
        s3d.transform(
            teal_elbow_fitting("teal_elbow_fitting"), x=0, y=0, z=16.82, rx=0, ry=0, rz=0
        ),
    )


def teal_elbow_fitting(
    name, w=42.02, depth=12.3, h=33.63, bore_d=8.3, bend_r=10, leg=20, turn=70, corner=3, overlap=5
):
    cx = -w / 2 + leg
    cz = -h / 2 + depth / 2 + bend_r
    theta = math.radians(turn)
    end = (cx + bend_r * math.sin(theta), 0, cz - bend_r * math.cos(theta))
    profile = s3d.rect(depth, depth, chamfer=corner)
    left = s3d.at(s3d.extrude(name, profile, leg), ry=90, x=cx - leg, z=cz - bend_r)
    upper = s3d.at(s3d.extrude("upper", profile, leg), ry=90 - turn, x=end[0], z=end[2])
    elbow = elbow_bend("bend", depth, bend_r, turn, corner, overlap)
    elbow = s3d.at(elbow, x=cx, z=cz)
    ob = s3d.join(left, upper, elbow)
    s3d.hole(ob, bore_d, on=s3d.Frame((cx - leg, 0, cz - bend_r), (-1, 0, 0)), depth=leg)
    s3d.hole(
        ob, bore_d, on=s3d.Frame(end, (math.cos(theta), 0, math.sin(theta))).move(z=leg), depth=leg
    )
    passage = bent_passage("passage", bend_r, bore_d, turn, overlap)
    passage = s3d.at(passage, x=cx, z=cz)
    return s3d.cut(ob, passage)


def elbow_bend(name, depth, radius, turn, corner, overlap):
    a = depth / 2
    p = s3d.poly(
        [
            (radius - a, -a + corner),
            (radius - a + corner, -a),
            (radius + a - corner, -a),
            (radius + a, -a + corner),
            (radius + a, a - corner),
            (radius + a - corner, a),
            (radius - a + corner, a),
            (radius - a, a - corner),
        ]
    )
    ob = s3d.revolve(name, p, angle=turn + 2 * overlap)
    return s3d.at(ob, rx=90, ry=90 + overlap)


def bent_passage(name, radius, diameter, turn, overlap):
    p = s3d.poly([s3d.arc(center=(radius, 0), r=diameter / 2, start=0, end=360)])
    ob = s3d.revolve(name, p, angle=turn + 2 * overlap)
    return s3d.at(ob, rx=90, ry=90 + overlap)
