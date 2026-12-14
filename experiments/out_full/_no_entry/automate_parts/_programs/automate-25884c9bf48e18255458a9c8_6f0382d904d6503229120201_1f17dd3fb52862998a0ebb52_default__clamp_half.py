import math

import sand3d as s3d


def clamp_half_alone():
    b0 = clamp_half_body()
    return s3d.assembly("clamp_half_alone", b0)


def clamp_half_body():
    return s3d.group(
        "clamp_half_body",
        s3d.transform(clamp_half("clamp_half"), x=0, y=0, z=3.45, rx=0, ry=0, rz=0),
    )


def clamp_half(
    name,
    width=10,
    depth=5,
    height=6.9,
    shoulder=1.55,
    saddle_z=-4.2,
    valley_d=1.2,
    valley_x=2.4,
    valley_z=0.86,
    slot_outer=4.6,
    slot_inner=3.5,
    slot_floor=-0.45,
    tab_inner=3.6,
    tab_outer=4.5,
):
    body = saddle_profile(
        name, width, depth, height, shoulder, saddle_z, valley_d, valley_x, valley_z
    )
    body = end_features(
        body, depth, height, shoulder, slot_outer, slot_inner, slot_floor, tab_inner, tab_outer
    )
    return body


def saddle_profile(name, width, depth, height, shoulder, saddle_z, valley_d, valley_x, valley_z):
    r = valley_d / 2
    a = math.degrees(math.atan2(valley_z - saddle_z, valley_x))
    outline = s3d.poly(
        [
            (-width / 2, -height / 2),
            (width / 2, -height / 2),
            (width / 2, shoulder),
            (valley_x + r, shoulder),
            (valley_x + r, valley_z),
            s3d.arc(center=(valley_x, valley_z), r=r, start=0, end=a - 180),
            s3d.arc(center=(0, saddle_z), r=width / 2, start=a, end=180 - a),
            s3d.arc(center=(-valley_x, valley_z), r=r, start=-a, end=-180),
            (-valley_x - r, shoulder),
            (-width / 2, shoulder),
        ]
    )
    return s3d.at(s3d.extrude(name, outline, depth, both=True), rx=90)


def end_features(
    body, depth, height, shoulder, slot_outer, slot_inner, slot_floor, tab_inner, tab_outer
):
    tool_frame = s3d.Frame((-(slot_outer + slot_inner) / 2, -depth / 4, shoulder))
    body = s3d.pocket(
        body,
        s3d.rect(slot_outer - slot_inner, depth / 2),
        depth=shoulder - slot_floor,
        on=tool_frame,
    )
    tab = s3d.at(
        s3d.extrude("tab", s3d.rect(tab_outer - tab_inner, depth / 2), height / 2 - shoulder),
        x=(tab_outer + tab_inner) / 2,
        y=-depth / 4,
        z=shoulder,
    )
    return s3d.join(body, tab)
