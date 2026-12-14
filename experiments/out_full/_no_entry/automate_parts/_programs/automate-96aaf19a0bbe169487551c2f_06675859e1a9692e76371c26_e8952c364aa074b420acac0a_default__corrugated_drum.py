import math

import sand3d as s3d


def corrugated_drum_alone():
    b0 = corrugated_drum_body()
    return s3d.assembly("corrugated_drum_alone", b0)


def corrugated_drum_body():
    return s3d.group(
        "corrugated_drum_body",
        s3d.transform(corrugated_drum("corrugated_drum"), x=0, y=0, z=72.64, rx=0, ry=0, rz=0),
    )


def corrugated_drum(name, length=381, outer_d=139.7, inner_d=127, rib_d=5.59, rib_count=30):
    full_length = length + 25.4
    body = s3d.at(s3d.extrude("tube", s3d.circle(outer_d), full_length, both=True), rx=90)
    bore = s3d.at(s3d.extrude("bore", s3d.circle(inner_d), full_length + 2, both=True), rx=90)
    s3d.cut(body, bore)
    body = s3d.transform(body, x=-2.03, y=12.7)
    ribs = s3d.at(
        s3d.extrude("rib", s3d.circle(rib_d), length, both=True),
        on=s3d.ring(rib_count, outer_d / 2),
    )
    ribs = s3d.transform(ribs, rx=90, x=-2.03, y=12.7)
    bar = s3d.at(
        s3d.extrude("web", s3d.rect(inner_d, 7.96), length, both=True), rx=90, x=-2.03, y=12.7
    )
    s3d.join(body, ribs, bar)
    return body
