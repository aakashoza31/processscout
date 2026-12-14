import math

import sand3d as s3d


def hotend_support_alone():
    b0 = hotend_support_body()
    return s3d.assembly("hotend_support_alone", b0)


def hotend_support_body():
    return s3d.group(
        "hotend_support_body",
        s3d.transform(hotend_support("hotend_support"), x=0, y=0, z=18, rx=0, ry=0, rz=0),
    )


def hotend_support(name, w=56, d=20, h=36, wall=6, shelf_t=6, hole_d=3, pitch=23, slot_pitch=30):
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, wall), h, both=True), y=(d - wall) / 2)
    shelf = s3d.at(s3d.extrude("shelf", s3d.rect(w, d - wall), shelf_t, both=True), y=-wall / 2)
    plate = s3d.join(plate, shelf)
    plate = shelf_details(plate, w, d, shelf_t, hole_d)
    plate = mounting_holes(plate, d, h, wall, hole_d, pitch, slot_pitch)
    return plate


def shelf_details(ob, w, d, t, bore):
    frames = s3d.grid(2, 1, w - 24, on=s3d.Frame((0, -d / 2, t / 2)))
    ob = s3d.hole(ob, t * 2, on=frames)
    inner = s3d.grid(2, 1, 14, on=s3d.Frame((0, -d / 2, 0), normal=(0, -1, 0)))
    outer = s3d.grid(2, 1, w - 6, on=s3d.Frame((0, -d / 2, 0), normal=(0, -1, 0)))
    ob = s3d.hole(ob, bore, depth=d / 2, on=inner)
    return s3d.hole(ob, bore, depth=d / 2, on=outer)


def mounting_holes(ob, d, h, wall, bore, pitch, slot_pitch):
    front = s3d.Frame((0, d / 2, 0), normal=(0, 1, 0))
    ob = s3d.hole(
        ob, bore, cbore=(5, 3.25), on=s3d.grid(3, 1, pitch, on=front.move(y=h / 2 - bore))
    )
    ob = s3d.hole(ob, 4, on=s3d.grid(2, 1, slot_pitch, on=front.move(y=-10.5)))
    profile = s3d.poly(
        [
            (-wall / 2, h),
            (wall / 2, h),
            (wall / 2, 0),
            s3d.arc(center=(0, 0), r=wall / 2, start=0, end=-180),
        ]
    )
    return s3d.pocket(
        ob, profile, depth=wall / 2, on=s3d.grid(2, 1, slot_pitch, on=front.move(y=-bore))
    )
