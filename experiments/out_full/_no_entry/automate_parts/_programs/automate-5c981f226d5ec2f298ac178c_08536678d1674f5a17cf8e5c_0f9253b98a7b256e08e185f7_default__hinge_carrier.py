import math

import sand3d as s3d


def hinge_carrier_alone():
    b0 = hinge_carrier_body()
    return s3d.assembly("hinge_carrier_alone", b0)


def hinge_carrier_body():
    return s3d.group(
        "hinge_carrier_body",
        s3d.transform(hinge_carrier("hinge_carrier"), x=0, y=0, z=11.36, rx=0, ry=0, rz=0),
    )


def hinge_carrier(
    name,
    w=70,
    d=63,
    h=22,
    boss_d=38,
    nose_d=25,
    pitch=25,
    bore_d=22,
    gap=10,
    bevel=2,
    web_shift=3.39,
    web_spread=1.74,
    groove=4.5,
):
    left = -w / 2 + boss_d / 2
    right = w / 2 - nose_d / 2
    outline = carrier_outline(left, right, pitch, boss_d, nose_d)
    plate = s3d.extrude(name, outline, h, both=True)
    s3d.chamfer(plate, bevel, edges="top bottom")
    slot = s3d.extrude("middle clearance", s3d.rect(w * 2, d * 2), gap, both=True)
    s3d.cut(plate, slot)
    web = s3d.at(
        s3d.extrude("rear web", s3d.circle(boss_d), gap, both=True),
        on=s3d.grid(1, 2, 0, pitch + 2 * web_spread).move(x=left - web_shift),
    )
    spine = s3d.at(
        s3d.extrude("spine", s3d.rect(boss_d, pitch + 2 * web_spread), gap, both=True),
        x=left - web_shift,
    )
    rear = s3d.join(spine, web)
    limit = s3d.extrude("groove limit", s3d.rect(w * 2, d - 2 * groove), gap, both=True)
    s3d.intersect(rear, limit)
    nose = nose_root("nose web", nose_d, gap)
    s3d.at(nose, x=right)
    s3d.join(plate, rear, nose)
    envelope = s3d.extrude("envelope", outline, h, both=True)
    s3d.intersect(plate, envelope)
    carrier_bores(plate, left, pitch, bore_d, w, d, gap)
    return plate


def carrier_outline(left, right, pitch, boss_d, nose_d):
    r = boss_d / 2
    rn = nose_d / 2
    a = math.degrees(
        math.atan2(-pitch / 2, right - left)
        + math.acos((r - rn) / math.hypot(right - left, pitch / 2))
    )
    return s3d.poly(
        [
            s3d.arc(center=(left, pitch / 2), r=r, start=a, end=180),
            (left - r, -pitch / 2),
            s3d.arc(center=(left, -pitch / 2), r=r, start=180, end=360 - a),
            s3d.arc(center=(right, 0), r=rn, start=-a, end=a),
        ]
    )


def nose_root(name, d, gap):
    r = gap / 2
    outer = d / 2 + r
    return s3d.revolve(
        name,
        s3d.poly(
            [(0, -r), (outer, -r), s3d.arc(center=(outer, 0), r=r, start=270, end=90), (0, r)]
        ),
    )


def carrier_bores(ob, left, pitch, bore_d, w, d, gap):
    s3d.hole(ob, bore_d, on=s3d.grid(1, 2, 0, pitch).move(x=left))
    s3d.hole(ob, gap / 2, on=s3d.Frame((-w / 2 + 4, d / 2, 0), normal=(0, 1, 0)))
