import math

import sand3d as s3d


def car_chassis_alone():
    b0 = car_chassis_body()
    return s3d.assembly("car_chassis_alone", b0)


def car_chassis_body():
    return s3d.group(
        "car_chassis_body",
        s3d.transform(car_chassis("car_chassis"), x=0, y=0, z=22.41, rx=0, ry=0, rz=0),
    )


def car_chassis(name, length=168, width=65, height=42.5, deck=20, rail=29.22, groove=6, bore=19):
    top = 22.32
    bottom = top - deck
    ob = s3d.at(s3d.extrude(name, chassis_plan(length, width, rail), deck), z=bottom)
    side = s3d.poly(
        [
            (-length / 2, bottom),
            s3d.arc(center=(-64, bottom), r=deck, start=180, end=90),
            (length / 2, top),
            (length / 2, -height),
            (-length / 2, -height),
        ]
    )
    s3d.intersect(ob, s3d.at(s3d.extrude("nose crown", side, width, both=True), rx=90))
    s3d.join(ob, underbody(length, top - height, bottom))
    s3d.hole(ob, bore, on=s3d.Frame((-length / 2, 0, -6.68), normal=(-1, 0, 0)), depth=52)
    s3d.pocket(ob, s3d.rect(length * 2, groove), depth=groove, on=s3d.Frame((0, 0, top)))
    axle_holes(ob, groove, top - 12.5, 84.03, -24.99)
    return ob


def chassis_plan(length, width, rail):
    h = rail / 2
    return s3d.poly(
        [
            (-length / 2, -h),
            s3d.arc(center=(-43.49, 22.31), r=54.81, start=222, end=270),
            (-43.49, -17.61),
            s3d.tangent_arc((-40.49, -h)),
            (-9.49, -h),
            s3d.tangent_arc((-6.49, -17.61)),
            (-6.49, -width / 2),
            (17.94, -width / 2),
            s3d.tangent_arc((24.77, -25.67)),
            (27.52, -17.61),
            s3d.tangent_arc((30.52, -h)),
            (78, -h),
            (length / 2, -10),
            (length / 2, 10),
            (78, h),
            (30.52, h),
            s3d.tangent_arc((27.52, 17.61)),
            (24.77, 25.67),
            s3d.tangent_arc((17.94, width / 2)),
            (-6.49, width / 2),
            (-6.49, 17.61),
            s3d.tangent_arc((-9.49, h)),
            (-40.49, h),
            s3d.tangent_arc((-43.49, 17.61)),
            (-43.49, width / 2),
            s3d.arc(center=(-43.49, -22.31), r=54.81, start=90, end=138),
        ]
    )


def underbody(length, low, high):
    upper = high + 12
    shape = s3d.body(
        "keel",
        [(-length / 2, 23.07), (-56, 23.07), (-50, 27), (-28, 27), (0, 27), (25, 20), (42, 1)],
        upper,
        [
            (-length / 2, low + 2),
            (-56, low + 2),
            (-55, low),
            (-28, low),
            (0, -15),
            (25, -4),
            (42, high),
        ],
        n=2,
    )
    return s3d.at(shape, rz=-90)


def axle_holes(ob, d, z, pitch, start):
    frame = s3d.Frame((start + pitch / 2, -32.5, z), normal=(0, -1, 0), up=(0, 0, 1))
    s3d.hole(ob, d, on=s3d.grid(2, 1, pitch, on=frame))
