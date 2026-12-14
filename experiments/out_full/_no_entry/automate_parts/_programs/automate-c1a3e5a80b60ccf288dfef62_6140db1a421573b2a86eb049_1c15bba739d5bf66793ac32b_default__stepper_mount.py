import math

import sand3d as s3d


def stepper_mount_alone():
    b0 = stepper_mount_body()
    return s3d.assembly("stepper_mount_alone", b0)


def stepper_mount_body():
    return s3d.group(
        "stepper_mount_body",
        s3d.transform(stepper_mount("stepper_mount"), x=0, y=0, z=8.5, rx=0, ry=0, rz=0),
    )


def stepper_mount(
    name, w=42, d=42, h=17, bore=22.3, t=4.3, rail_d=9.4, pitch=31, screw=3.5, counter=6, corner=1
):
    bottom = -h / 2
    base = s3d.at(s3d.extrude(name, s3d.rect(w, d - rail_d), t), y=-rail_d / 2, z=bottom)
    rail = s3d.at(
        s3d.extrude("rail", s3d.rect(w, rail_d, r=corner), h), y=(d - rail_d) / 2, z=bottom
    )
    s3d.join(base, rail)
    s3d.hole(base, bore, on=s3d.Frame((0, 0, bottom + t)))
    mounting_bores(base, pitch, screw, counter, bottom + t, h / 2)
    cross_bores(base, d / 2, rail_d, 2, -11, 6, 3.24, 4.92, 7.5, 2.5)
    return base


def mounting_bores(ob, pitch, screw, counter, plate_top, rail_top):
    s3d.hole(ob, screw, on=s3d.Frame((pitch / 2, -pitch / 2, plate_top)))
    s3d.hole(ob, screw, cbore=(counter, 2), on=s3d.Frame((-pitch / 2, -pitch / 2, plate_top)))
    s3d.hole(
        ob,
        screw,
        cbore=(counter, 3),
        on=s3d.grid(2, 1, pitch, on=s3d.Frame((0, pitch / 2, rail_top))),
    )


def cross_bores(ob, front, depth, z, left, right, small, large, head, recess):
    s3d.hole(
        ob,
        small,
        depth=depth,
        cbore=(head, recess),
        on=s3d.Frame((left, front, z), normal=(0, 1, 0)),
    )
    s3d.hole(ob, large, depth=depth, on=s3d.Frame((right, front, z), normal=(0, 1, 0)))
