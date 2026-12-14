import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=22.23, rx=0, ry=0, rz=0),
    )


def mounting_plate(
    name,
    w=400.05,
    d=400.05,
    t=44.45,
    outside_d=513.08,
    bolt_d=16.26,
    counter_d=24.13,
    counter_depth=16.51,
    outer_pitch=226.3,
    side_pitch=160.02,
    recess_d=198.12,
    recess_depth=19.05,
    bottom_d=49.96,
    bottom_depth=15.88,
    inner_pitch=82.55,
    inner_d=12.7,
):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    rim = s3d.extrude("rim", s3d.circle(outside_d), t, both=True)
    plate = s3d.intersect(plate, rim)
    mounting_bores(plate, bolt_d, counter_d, counter_depth, outer_pitch, side_pitch, t / 2)
    s3d.hole(plate, recess_d, depth=recess_depth, on=s3d.Frame((0, 0, t / 2)))
    s3d.hole(plate, inner_d, on=s3d.ring(8, inner_pitch).move(z=t / 2))
    s3d.hole(plate, bottom_d, depth=bottom_depth, on=s3d.Frame((0, 0, -t / 2), normal=(0, 0, -1)))
    return plate


def mounting_bores(plate, diameter, counter_d, depth, outer_pitch, side_pitch, top):
    s3d.hole(
        plate, diameter, cbore=(counter_d, depth), on=s3d.ring(4, outer_pitch, start=45).move(z=top)
    )
    s3d.hole(plate, diameter, cbore=(counter_d, depth), on=s3d.ring(4, side_pitch).move(z=top))
