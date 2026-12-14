import math

import sand3d as s3d


def drumstick_1_alone():
    b0 = drumstick_1_body()
    return s3d.assembly("drumstick_1_alone", b0)


def drumstick_1_body():
    return s3d.group(
        "drumstick_1_body",
        s3d.transform(drumstick_1("drumstick_1"), x=0, y=0, z=8, rx=0, ry=0, rz=0),
    )


def drumstick_1(
    name,
    t=5.794,
    eye_d=23.81,
    eye_x=-12.26,
    tip_x=19.74,
    handle_w=10,
    blend_d=25.4,
    blend_x=4.83,
    bore_d=16,
    lip_d=13.97,
    lip_t=0.794,
    base_z=-7.994,
    rim_r=1.59,
):
    blend_y = (blend_d + handle_w) / 2
    a = math.degrees(math.atan2(blend_y, blend_x - eye_x))
    # The large eye and the narrow handle meet on two tangent relief arcs.
    outline = s3d.poly(
        [
            (tip_x, handle_w / 2),
            (blend_x, handle_w / 2),
            s3d.arc(center=(blend_x, blend_y), r=blend_d / 2, start=270, end=180 + a),
            s3d.arc(center=(eye_x, 0), r=eye_d / 2, start=a, end=360 - a),
            s3d.arc(center=(blend_x, -blend_y), r=blend_d / 2, start=180 - a, end=90),
            (tip_x, -handle_w / 2),
            s3d.arc(center=(tip_x, 0), r=handle_w / 2, start=270, end=360 + 90),
        ]
    )
    body = s3d.at(s3d.extrude(name, outline, t), z=base_z)
    body = round_rim(body, eye_x, eye_d / 2, rim_r, t, lip_t, base_z, tip_x + handle_w / 2)
    eye_bore(body, eye_x, bore_d, lip_d, t - lip_t, base_z)
    mounting_holes(body, eye_x, tip_x, base_z + t - lip_t)
    return body


def round_rim(body, x, radius, fillet_r, height, lip_t, z, end):
    section = s3d.poly(
        [
            (0, 0),
            (radius, 0),
            (radius, height - fillet_r),
            s3d.arc(center=(radius - fillet_r, height - fillet_r), r=fillet_r, start=0, end=90),
            (0, height),
        ]
    )
    cap = s3d.at(s3d.revolve("rounded_eye", section), x=x, z=z)
    start = x
    extension = s3d.at(
        s3d.box("rim_limit", end - start, radius * 2, height - lip_t), x=(start + end) / 2, z=z
    )
    return s3d.intersect(body, s3d.join(cap, extension))


def eye_bore(body, x, diameter, lip, depth, z):
    s3d.hole(body, lip, on=(x, 0))
    s3d.hole(body, diameter, depth=depth, on=s3d.Frame((x, 0, z), normal=(0, 0, -1)))


def mounting_holes(
    body, eye_x, tip_x, top_z, small_d=1.59, pitch_r=9.53, screw_d=3.3, spacing=12, sink_d=6.35
):
    s3d.hole(body, small_d, on=s3d.ring(6, pitch_r, on=s3d.Frame((eye_x, 0, top_z))))
    s3d.hole(
        body,
        screw_d,
        on=s3d.grid(2, 1, spacing).move(x=tip_x - spacing / 2, z=top_z),
        csk=(sink_d, 90),
    )
