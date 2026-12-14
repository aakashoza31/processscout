import math

import sand3d as s3d


def linear_carriage_alone():
    b0 = linear_carriage_body()
    return s3d.assembly("linear_carriage_alone", b0)


def linear_carriage_body():
    return s3d.group(
        "linear_carriage_body",
        s3d.transform(linear_carriage("linear_carriage"), x=0, y=0, z=39, rx=0, ry=0, rz=0),
    )


def linear_carriage(
    name,
    w=67,
    d=24,
    h=78,
    leg_w=22,
    wall=4,
    head_h=12,
    head_depth=9.5,
    bore_pitch=36.14,
    bore_d=5.5,
    center_d=4.5,
    fin_reach=10,
):
    top = h / 2
    back = d / 2
    front = back - head_depth
    beam = s3d.extrude(name, s3d.rect(w, head_h, r=wall), head_depth)
    beam = s3d.at(beam, rx=90, y=back, z=top - head_h / 2)
    trim = s3d.extrude(
        "slope",
        s3d.poly(
            [
                (front, top - wall / 2),
                (back - wall, top),
                (back, top),
                (back, top + wall),
                (front, top + wall),
            ]
        ),
        w,
        both=True,
    )
    trim = s3d.at(trim, rx=90, rz=90)
    beam = s3d.cut(beam, trim)
    beam = mounting_holes(beam, bore_pitch, bore_d, center_d, back, top - head_h / 2)
    x = -w / 2 + wall + leg_w / 2
    upper = s3d.at(
        s3d.extrude("upper", s3d.rect(leg_w, wall, r=wall / 2), top - head_h - 1),
        x=x,
        y=back - wall / 2,
        z=1,
    )
    shelf = s3d.extrude("shelf", s3d.rect(leg_w, wall, r=wall / 2), d - wall / 2)
    shelf = s3d.at(shelf, rx=90, x=x, y=back, z=wall / 2)
    lower = s3d.at(
        s3d.extrude("lower", s3d.rect(leg_w, wall / 2), top + 1), x=x, y=-back + wall / 4, z=-top
    )
    beam = s3d.join(beam, upper, shelf, lower)
    fin = end_fin(w, wall, top, front, fin_reach)
    return s3d.join(beam, fin, s3d.transform(s3d.copy(fin), mirror="x"))


def mounting_holes(ob, pitch, d, center_d, y, z):
    frame = s3d.Frame((0, y, z), normal=(0, 1, 0))
    ob = s3d.hole(ob, d, on=s3d.grid(2, 1, pitch, on=frame))
    return s3d.hole(ob, center_d, on=frame)


def end_fin(w, t, top, front, reach):
    tip = front - reach
    profile = s3d.poly(
        [(w / 2 - t / 4, tip), (w / 2, tip), (w / 2, front + t), (w / 2 - t, front + t)]
    )
    fin = s3d.at(s3d.extrude("end fin", profile, t), z=top - t * 2 - t / 4)
    frame = s3d.Frame((w / 2, front - reach / 2, top - t * 2 - t / 4 + t / 2), normal=(1, 0, 0))
    return s3d.pocket(fin, s3d.rect(reach - t / 2, t / 2), depth=t * 2, on=frame)
