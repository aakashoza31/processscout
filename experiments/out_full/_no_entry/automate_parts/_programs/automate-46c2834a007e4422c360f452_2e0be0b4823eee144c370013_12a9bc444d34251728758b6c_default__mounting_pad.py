import math

import sand3d as s3d


def mounting_pad_alone():
    b0 = mounting_pad_body()
    return s3d.assembly("mounting_pad_alone", b0)


def mounting_pad_body():
    return s3d.group(
        "mounting_pad_body",
        s3d.transform(mounting_pad("mounting_pad"), x=0, y=0, z=11.51, rx=0, ry=0, rz=0),
    )


def mounting_pad(
    name,
    w=40,
    d=14,
    h=23,
    web_t=4,
    corner=4,
    ear_t=2.75,
    ear_z=8.125,
    ear_r=5,
    ear_x=15,
    ear_y=2,
    blend_x=6.24,
    blend_y=6.82,
    bore=3.2,
    hole_offset=0.6,
    recess=3,
    recess_depth=1,
    pitch_x=4.8,
    pitch_z=5.5,
):
    web = s3d.at(
        s3d.extrude(name, s3d.rect(w, h, r=corner), web_t, both=True), rx=90, y=-d / 2 + web_t / 2
    )
    upper = s3d.at(
        mounting_ear("ear", w, d, web_t, ear_t, ear_r, ear_x, ear_y, blend_x, blend_y), z=ear_z
    )
    trim = s3d.at(s3d.extrude("outline", s3d.rect(w, h, r=corner), d * 2, both=True), rx=90)
    upper = s3d.intersect(upper, trim)
    web = s3d.join(web, upper, s3d.transform(s3d.copy(upper), mirror="z"))
    s3d.hole(web, bore, on=(ear_x, ear_y - hole_offset))
    rear_recesses(web, recess, recess_depth, pitch_x, pitch_z, d)
    return web


def mounting_ear(name, w, d, web_t, t, r, x, y, bx, by):
    tangent = math.degrees(math.atan2(by - y, bx - x))
    slope = math.degrees(math.atan(0.18)) - 90
    outline = s3d.poly(
        [
            (-w / 2, -d / 2 + web_t / 2),
            (w / 2, -d / 2 + web_t / 2),
            (w / 2, y),
            s3d.arc(center=(x, y), r=r, start=0, end=tangent),
            s3d.arc(center=(bx, by), r=r, start=tangent - 180, end=slope),
            (-w / 2, -d / 2 + web_t),
        ]
    )
    return s3d.extrude(name, outline, t, both=True)


def rear_recesses(ob, diameter, depth, px, pz, d):
    frame = s3d.Frame((0.05, -d / 2, 0), normal=(0, -1, 0), up=(0, 0, 1))
    s3d.hole(ob, diameter, depth=depth, on=s3d.grid(8, 4, px, pz, on=frame))
