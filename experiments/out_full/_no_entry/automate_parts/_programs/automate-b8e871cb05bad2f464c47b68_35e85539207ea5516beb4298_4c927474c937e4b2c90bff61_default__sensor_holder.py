import math

import sand3d as s3d


def sensor_holder_alone():
    b0 = sensor_holder_body()
    return s3d.assembly("sensor_holder_alone", b0)


def sensor_holder_body():
    return s3d.group(
        "sensor_holder_body",
        s3d.transform(sensor_holder("sensor_holder"), x=0, y=0, z=16, rx=0, ry=0, rz=0),
    )


def sensor_holder(
    name,
    width=30,
    depth=10,
    height=32,
    bore_d=30.4,
    axis_y=15.49,
    corner=4,
    slot_outer=38,
    slot_inner=34,
    slot_length=7,
    pitch=13,
):
    outline = s3d.poly(
        [
            (-width / 2, -depth / 2),
            (width / 2, -depth / 2),
            (width / 2, depth / 2 - corner),
            (width / 2 - corner, depth / 2),
            (-width / 2 + corner, depth / 2),
            (-width / 2, depth / 2 - corner),
        ]
    )
    holder = s3d.extrude(name, outline, height, both=True)
    holder = curved_bore(holder, bore_d, axis_y, height)
    holder = annular_slots(holder, slot_outer, slot_inner, slot_length, pitch, axis_y)
    return holder


def curved_bore(holder, diameter, axis_y, height):
    return s3d.hole(holder, diameter, on=s3d.local(holder, 0, axis_y, height / 2))


def annular_slots(holder, outer, inner, length, pitch, axis_y):
    tool = s3d.extrude("annular_slot", s3d.circle(outer), length, both=True)
    tool = s3d.hole(tool, inner)
    tool = s3d.transform(tool, y=axis_y, z=pitch / 2)
    other = s3d.transform(s3d.copy(tool), mirror="z")
    return s3d.cut(holder, tool, other)
