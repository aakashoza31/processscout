import math

import sand3d as s3d


def slotted_wheel_alone():
    b0 = slotted_wheel_body()
    return s3d.assembly("slotted_wheel_alone", b0)


def slotted_wheel_body():
    return s3d.group(
        "slotted_wheel_body",
        s3d.transform(slotted_wheel("slotted_wheel"), x=0, y=0, z=4, rx=0, ry=0, rz=0),
    )


def slotted_wheel(
    name,
    w=65,
    d=45,
    t=8,
    bore_d=15.1,
    counter_d=35.2,
    slot_w=6,
    bore_x=-10,
    slot_start=15.5,
    recess_depth=3,
    web=2,
):
    r = d / 2
    nose = w / 2
    outline = s3d.poly(
        [
            (bore_x, -r),
            s3d.spline(
                [
                    (bore_x, -r),
                    (bore_x + (nose - bore_x) * 0.707, -r * 0.707),
                    (nose, 0),
                    (bore_x + (nose - bore_x) * 0.707, r * 0.707),
                    (bore_x, r),
                ],
                tangents=((1, 0), (-1, 0)),
            ),
            s3d.arc(center=(bore_x, 0), r=r, start=90, end=270),
        ]
    )
    plate = s3d.extrude(name, outline, t, both=True)
    plate = counterbore(plate, bore_d, counter_d, recess_depth, bore_x)
    return nose_slot(plate, nose, slot_start, slot_w, t - web)


def counterbore(ob, d, counter_d, depth, x):
    return s3d.hole(ob, d, on=ob.face("top").move(x=x), cbore=(counter_d, depth))


def nose_slot(ob, nose, start, width, depth):
    return s3d.pocket(
        ob, s3d.rect(2 * (nose - start), width), depth=depth, on=ob.face("top").move(x=nose)
    )
