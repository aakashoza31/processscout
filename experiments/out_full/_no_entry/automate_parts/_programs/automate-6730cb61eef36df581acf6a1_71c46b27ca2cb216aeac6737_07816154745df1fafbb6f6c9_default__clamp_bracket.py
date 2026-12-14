import math

import sand3d as s3d


def clamp_bracket_alone():
    b0 = clamp_bracket_body()
    return s3d.assembly("clamp_bracket_alone", b0)


def clamp_bracket_body():
    return s3d.group(
        "clamp_bracket_body",
        s3d.transform(clamp_bracket("clamp_bracket"), x=0, y=0, z=15.09, rx=0, ry=0, rz=0),
    )


def clamp_bracket(
    name,
    w=31,
    d=56.27,
    h=29,
    hook_y=19.65,
    hook_z=6,
    outer_d=17,
    bore_d=9.1,
    back_y=-15.65,
    back_bore=22,
    mouth=14,
    draft=1,
    hole_d=2.85,
    pitch_radius=8.08,
):
    r = outer_d / 2
    inner = bore_d / 2
    side = s3d.poly(
        [
            (-d / 2, -h / 2),
            (-1, -h / 2),
            (7, -6.4),
            (5.7, -4),
            s3d.arc(center=(8.82, -1.52), r=4, start=218, end=128),
            (
                hook_y + inner * math.cos(math.radians(128)),
                hook_z + inner * math.sin(math.radians(128)),
            ),
            s3d.arc(center=(hook_y, hook_z), r=inner, start=128, end=-52),
            s3d.arc(center=(18.83, -1.45), r=1, start=128, end=270),
            s3d.arc(center=(hook_y, hook_z), r=r, start=-95.5, end=90),
            (-d / 2, h / 2),
        ]
    )
    solid = s3d.at(s3d.extrude(name, side, w, both=True), rx=90, rz=90)
    plan = s3d.poly(
        [
            (-w / 2, hook_y + r),
            (w / 2, hook_y + r),
            (w / 2, back_y),
            s3d.arc(center=(0, back_y), r=w / 2, start=0, end=-54),
            (mouth / 2, back_y - back_bore / 2),
            (mouth / 2, back_y),
            (-mouth / 2, back_y),
            (-mouth / 2, back_y - back_bore / 2),
            s3d.arc(center=(0, back_y), r=w / 2, start=-126, end=-180),
        ]
    )
    envelope = s3d.extrude("plan", plan, h, both=True)
    s3d.hole(envelope, back_bore, on=(0, back_y))
    solid = s3d.intersect(solid, envelope)
    limit = s3d.loft(
        "draft", s3d.station(-h / 2, w - 2 * draft, d * 2, n=40), s3d.station(h / 2, w, d * 2, n=40)
    )
    solid = s3d.intersect(solid, limit)
    return mounting_holes(solid, hole_d, pitch_radius)


def mounting_holes(ob, diameter, radius, depth=7):
    frame = s3d.Frame((0.14, 0.69, -8), normal=(0, 1, -1)).offset(depth / 2)
    return s3d.hole(ob, diameter, depth=depth, on=s3d.ring(4, radius, start=45, on=frame))
