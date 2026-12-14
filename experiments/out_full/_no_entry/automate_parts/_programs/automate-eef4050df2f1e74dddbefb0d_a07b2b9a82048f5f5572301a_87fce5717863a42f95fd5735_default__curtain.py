import math

import sand3d as s3d


def curtain_alone():
    b0 = curtain_body()
    return s3d.assembly("curtain_alone", b0)


def curtain_body():
    return s3d.group(
        "curtain_body",
        s3d.transform(curtain("curtain"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0),
    )


def curtain(
    name,
    w=72.45,
    d=21.9,
    h=5,
    t=1,
    neck=15.5,
    center=3.75,
    right_d=60,
    left_d=78.7,
    lip=5,
    radius=1,
    bore=5,
):
    left_r = left_d / 2
    right_r = right_d / 2
    a = neck / 2
    xl = center - math.sqrt(left_r * left_r - a * a)
    xr = center + math.sqrt(right_r * right_r - a * a)
    shoulder = d / 2
    outline = s3d.poly(
        [
            (xl, -a),
            (-shoulder, -a),
            (-shoulder, -d / 2),
            (shoulder, -d / 2),
            (shoulder, -a),
            (xr, -a),
            s3d.arc(
                center=(center, 0),
                r=right_r,
                start=-math.degrees(math.asin(a / right_r)),
                end=math.degrees(math.asin(a / right_r)),
            ),
            (shoulder, a),
            (shoulder, d / 2),
            (-shoulder, d / 2),
            (-shoulder, a),
            (xl, a),
            s3d.arc(
                center=(center, 0),
                r=left_r,
                start=180 - math.degrees(math.asin(a / left_r)),
                end=180 + math.degrees(math.asin(a / left_r)),
            ),
        ],
        fillet=radius,
    )
    plate = s3d.at(s3d.extrude(name, outline, t), z=-h / 2)
    plate = s3d.hole(plate, bore, on=(center, 0), csk=(bore + t * 0.8, 45))
    left = curved_lip("left", left_r, lip, neck, h, radius, center, 180)
    right = curved_lip("right", right_r, lip, neck, h, radius, center, 0)
    return s3d.join(plate, left, right)


def curved_lip(name, r, width, neck, h, rounding, center, angle):
    inner = r - width
    half = neck / 2
    outer_angle = math.degrees(math.asin(half / r))
    inner_angle = math.degrees(math.asin(half / inner))
    profile = s3d.poly(
        [
            (math.sqrt(r * r - half * half), -half),
            s3d.arc(center=(0, 0), r=r, start=-outer_angle, end=outer_angle),
            (math.sqrt(inner * inner - half * half), half),
            s3d.arc(center=(0, 0), r=inner, start=inner_angle, end=-inner_angle),
        ],
        fillet=rounding,
    )
    ob = s3d.extrude(name, profile, h)
    ob = s3d.fillet(ob, rounding, edges="top")
    return s3d.at(ob, x=center, z=-h / 2, rz=angle)
