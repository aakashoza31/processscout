import math

import sand3d as s3d


def p0000127_alone():
    b0 = p0000127_body()
    return s3d.assembly("p0000127_alone", b0)


def p0000127_body():
    return s3d.group(
        "p0000127_body",
        s3d.transform(p0000127("p0000127"), x=0, y=0, z=37.66, rx=0, ry=0, rz=0),
    )


def p0000127(
    name,
    diameter=69.09,
    thickness=12.7,
    bore=36.58,
    bolt_d=6.73,
    bolt_r=29.36,
    rear_bore=38.35,
    mouth=48.26,
    bevel=0.51,
    groove=0.88,
):
    r = diameter / 2
    h = thickness / 2
    body = s3d.revolve(
        name,
        s3d.poly(
            [
                (r - bevel, -h),
                (r, -h + bevel),
                (r, -groove / 2),
                (r - bevel, 0),
                (r, groove / 2),
                (r, h - bevel),
                (r - bevel, h),
                (mouth / 2, h),
                (mouth / 2, h - 1.82),
                (41.91 / 2, h - 1.24),
                (41.54 / 2, h - 1.17),
                (bore / 2, h - 1.17),
                (bore / 2, 1.04),
                (rear_bore / 2, -0.06),
                (rear_bore / 2, -h + bevel),
                (rear_bore / 2 + bevel, -h),
            ]
        ),
    )
    bolt_holes(body, bolt_d, bolt_r, thickness)
    auxiliary_holes(body, 5.56, 49.9, -15.48, thickness)
    return s3d.at(body, rx=90)


def bolt_holes(body, diameter, radius, depth):
    s3d.hole(body, diameter, depth=depth, on=s3d.ring(6, radius))


def auxiliary_holes(body, diameter, pitch, height, depth):
    s3d.hole(body, diameter, depth=depth, on=s3d.grid(2, 1, pitch).move(y=height))
