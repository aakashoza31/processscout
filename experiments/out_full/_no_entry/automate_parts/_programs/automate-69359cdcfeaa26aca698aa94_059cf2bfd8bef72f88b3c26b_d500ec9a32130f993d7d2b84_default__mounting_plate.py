import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=14, rx=0, ry=0, rz=0),
    )


def mounting_plate(
    name,
    length=240.5,
    width=100,
    thickness=28,
    plate_t=10,
    shoulder=82.25,
    lug_x=106.25,
    lug_width=44,
    lug_bore=14.5,
    collar_d=18.5,
    main_x=-26.5,
    main_d=41,
    pad_d=18.2,
    small_d=14.2,
    hole_pitch=47,
    end_hole_x=-86.5,
    end_pitch=35,
    nose_hole_x=48.5,
    mounting_x=72.25,
    mounting_pitch=80,
    mounting_d=3.5,
    screw_d=5,
    screw_recess=11,
    corner=5,
    skirt_wall=3,
    skirt_angle=30,
    skirt_start=110,
    skirt_height=25,
    pad_t=2,
):
    r = width / 2
    cx = -length / 2 + r
    top = thickness / 2
    bottom = top - plate_t
    outline = s3d.poly(
        [
            (cx, -r),
            (shoulder - corner, -r),
            s3d.arc(center=(shoulder - corner, -r + corner), r=corner, start=270, end=360),
            (shoulder, r - corner),
            s3d.arc(center=(shoulder - corner, r - corner), r=corner, start=0, end=90),
            (cx, r),
            s3d.arc(center=(cx, 0), r=r, start=90, end=270),
        ]
    )
    plate = s3d.at(s3d.extrude(name, outline, plate_t), z=bottom)
    neck = s3d.at(
        s3d.extrude("neck", s3d.rect(lug_x - shoulder, lug_width), plate_t),
        x=(shoulder + lug_x) / 2,
        z=bottom,
    )
    lug = s3d.at(s3d.extrude("lug", s3d.circle(thickness), lug_width, both=True), x=lug_x, rx=90)
    s3d.join(plate, neck, lug)
    collar = s3d.at(s3d.cylinder("collar", collar_d, pad_t), x=lug_x, y=-lug_width / 2, rx=90)
    s3d.join(plate, collar, s3d.transform(s3d.copy(collar), mirror="y"))
    s3d.hole(plate, lug_bore, on=s3d.Frame((lug_x, -lug_width / 2 - pad_t, 0), (0, -1, 0)))
    add_pad(plate, main_x, 0, main_d + 2 * pad_t, main_d, bottom, pad_t)
    add_pad(plate, nose_hole_x, 0, pad_d, small_d, bottom, pad_t)
    pads = s3d.grid(1, 2, 0, end_pitch, on=s3d.Frame((end_hole_x, 0, bottom - pad_t)))
    s3d.join(plate, s3d.at(s3d.cylinder("pads", pad_d, pad_t), on=pads))
    s3d.hole(plate, small_d, on=s3d.grid(1, 2, 0, end_pitch, on=s3d.Frame((end_hole_x, 0, top))))
    s3d.hole(
        plate, mounting_d, on=s3d.grid(1, 2, 0, mounting_pitch, on=s3d.Frame((mounting_x, 0, top)))
    )
    s3d.hole(
        plate,
        screw_d,
        cbore=(screw_recess, pad_t),
        on=s3d.grid(2, 2, hole_pitch, hole_pitch, on=s3d.Frame((main_x, 0, bottom), (0, 0, -1))),
    )
    add_skirts(plate, cx, r, skirt_wall, skirt_start, skirt_angle, top - skirt_height, skirt_height)
    return plate


def add_pad(ob, x, y, diameter, bore, z, depth):
    pad = s3d.at(s3d.cylinder("pad", diameter, depth), x=x, y=y, z=z - depth)
    s3d.join(ob, pad)
    s3d.hole(ob, bore, on=(x, y))


def add_skirts(ob, x, r, wall, start, angle, z, height):
    outline = s3d.poly(
        [
            s3d.arc(center=(x, 0), r=r, start=start, end=start + angle),
            s3d.arc(center=(x, 0), r=r - wall, start=start + angle, end=start),
        ]
    )
    skirt = s3d.at(s3d.extrude("skirt", outline, height), z=z)
    s3d.join(ob, skirt, s3d.transform(s3d.copy(skirt), mirror="y"))
