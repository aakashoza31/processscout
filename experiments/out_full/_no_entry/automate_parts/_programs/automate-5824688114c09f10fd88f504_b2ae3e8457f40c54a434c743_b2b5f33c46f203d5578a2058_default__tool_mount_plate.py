import math

import sand3d as s3d


def tool_mount_plate_alone():
    b0 = tool_mount_plate_body()
    return s3d.assembly("tool_mount_plate_alone", b0)


def tool_mount_plate_body():
    return s3d.group(
        "tool_mount_plate_body",
        s3d.transform(tool_mount_plate("tool_mount_plate"), x=0, y=0, z=13, rx=0, ry=0, rz=0),
    )


def tool_mount_plate(
    name, w=91, d=70, h=26, small_d=3.5, medium_d=4.5, pitch_r=27.5, inner_r=12.5, lug_t=11
):
    cx = -(w - d) / 2
    top = h / 2
    shoulder = top - 2.5
    base = -9.5
    plate = s3d.at(
        s3d.revolve(
            name, s3d.poly([(0, base), (d / 2, base), (d / 2, shoulder), (33.5, top), (0, top)])
        ),
        x=cx,
    )
    plate = underside(plate, cx, base, 67, 1.5)
    lug = s3d.at(s3d.extrude("lug", s3d.rect(26, lug_t), 23.25), x=w / 2 - 13, y=15.75, z=-top)
    plate = s3d.join(plate, lug)
    plate = mounting_holes(plate, cx, pitch_r, small_d, top, base)
    plate = inner_holes(plate, cx, inner_r, medium_d, top)
    plate = s3d.hole(
        plate, 5.5, on=s3d.grid(1, 2, 0, 10, on=s3d.Frame((35.75, 10.25, 1.75), normal=(0, -1, 0)))
    )
    return plate


def underside(ob, cx, z, d, depth):
    tool = s3d.at(s3d.cone("underside", d + 1.8, depth, d2=d), x=cx, z=z)
    return s3d.cut(ob, tool)


def mounting_holes(ob, cx, r, d, top, bottom):
    frames = s3d.ring(12, r, start=15, on=s3d.Frame((cx, 0, top)))
    ob = s3d.hole(ob, d, depth=11, on=frames)
    tools = s3d.at(
        s3d.cone("tapered counterbores", 8.5, 10, d2=6.5),
        on=s3d.ring(12, r, start=15, on=s3d.Frame((cx, 0, -8))),
    )
    return s3d.cut(ob, tools)


def inner_holes(ob, cx, r, d, top):
    recess = s3d.at(
        s3d.cone("inner recess", 18.5, 16, d2=15.5),
        on=s3d.ring(3, r, start=90, on=s3d.Frame((cx, 0, -8))),
    )
    ob = s3d.cut(ob, recess)
    ob = s3d.hole(ob, 5.5, on=s3d.ring(3, r, start=90, on=s3d.Frame((cx, 0, top))))
    bosses = s3d.at(
        s3d.cone("boss", 6.5, 5, d2=10), on=s3d.ring(3, 17.5, start=30, on=s3d.Frame((cx, 0, -13)))
    )
    ob = s3d.join(ob, bosses)
    return s3d.hole(ob, d, on=s3d.ring(3, 17.5, start=30, on=s3d.Frame((cx, 0, top))))
