import math

import sand3d as s3d


def pivot_knob_alone():
    b0 = pivot_knob_body()
    return s3d.assembly("pivot_knob_alone", b0)


def pivot_knob_body():
    return s3d.group(
        "pivot_knob_body",
        s3d.transform(pivot_knob("pivot_knob"), x=0, y=0, z=37.5, rx=0, ry=0, rz=0),
    )


def pivot_knob(
    name, d=34, h=75, bore_d=12, flange_h=2.5, body_d=30, pitch_r=6.93, mouth_d=15, root_r=1
):
    body = s3d.at(s3d.cylinder(name, body_d, h - flange_h), z=-h / 2)
    flange = s3d.at(s3d.cylinder("flange", d, flange_h), z=h / 2 - flange_h)
    body = s3d.join(body, flange)
    body = trefoil_bore(body, bore_d, pitch_r, root_r)
    body = s3d.hole(body, mouth_d, depth=flange_h, on=body.face("top"))
    return body


def trefoil_bore(ob, diameter, radius, fillet_r):
    r = diameter / 2
    x = radius * math.sqrt(3) / 2
    y = radius / 2
    rise = math.sqrt((r + fillet_r) ** 2 - x * x)
    q = y + rise
    a = math.degrees(math.atan2(rise, x))
    outline = s3d.poly(
        [
            s3d.arc(center=(x, y), r=r, start=180 - a, end=a - 120),
            s3d.arc(center=(q * math.sqrt(3) / 2, -q / 2), r=fillet_r, start=a + 60, end=240 - a),
            s3d.arc(center=(0, -radius), r=r, start=60 - a, end=a - 240),
            s3d.arc(center=(-q * math.sqrt(3) / 2, -q / 2), r=fillet_r, start=a - 60, end=120 - a),
            s3d.arc(center=(-x, y), r=r, start=-60 - a, end=a - 360),
            s3d.arc(center=(0, q), r=fillet_r, start=a - 180, end=-a),
        ]
    )
    return s3d.pocket(ob, outline, on=ob.face("top"))
