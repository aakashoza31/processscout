import math

import sand3d as s3d


def track_slat_alone():
    b0 = track_slat_body()
    return s3d.assembly("track_slat_alone", b0)


def track_slat_body():
    return s3d.group(
        "track_slat_body",
        s3d.transform(track_slat("track_slat"), x=0, y=0, z=13.01, rx=0, ry=0, rz=0),
    )


def track_slat(name, length=86.02, width=56.52, height=26.02, thickness=3, bore_d=10, pitch=15):
    span = length - 2 * thickness
    lug_pitch = width - 21.02
    bottom = s3d.at(
        s3d.extrude(name, s3d.rect(span - 2 * thickness, lug_pitch, r=bore_d / 2), thickness),
        y=-1,
        z=-height / 2,
    )
    top = s3d.at(s3d.box("cap", span, pitch, thickness), y=2.25, z=height / 2 - thickness)
    profile = s3d.poly(
        [
            (-0.25, -10),
            (2.75, -10),
            (2.75, 3),
            s3d.arc(center=(9.75, 3), r=7, start=180, end=90),
            (-5.25, 10),
            s3d.arc(center=(-5.25, 5), r=5, start=90, end=0),
            (-0.25, -10),
        ]
    )
    web = s3d.at(s3d.extrude("web", profile, span, both=True), rx=90, rz=90)
    s3d.join(bottom, top, web)
    perforate_web(bottom, bore_d, pitch)
    end = end_plate("end", thickness, bore_d, lug_pitch)
    end = s3d.at(end, x=length / 2 - thickness / 2)
    other = s3d.transform(s3d.copy(end), mirror="x")
    return s3d.join(bottom, end, other)


def perforate_web(ob, diameter, pitch):
    frame = s3d.Frame((-8.5, 9.75, 0), normal=(0, 1, 0), up=(0, 0, 1))
    s3d.hole(ob, diameter, on=s3d.grid(4, 1, pitch, on=frame), depth=pitch)
    s3d.hole(ob, diameter * 1.5, on=s3d.Frame((29, 9.75, 0), normal=(0, 1, 0)), depth=pitch)
    return ob


def end_plate(name, thickness, diameter, pitch):
    front = -1 - pitch / 2
    back = -1 + pitch / 2
    divide = -3.25
    outline = s3d.poly(
        [
            (divide, -13),
            (back, -13),
            (back, -10),
            s3d.arc(center=(back, 1.5), r=11.5, start=-90, end=90),
            (divide, 13),
        ]
    )
    plate = s3d.extrude(name, outline, thickness, both=True)
    s3d.hole(plate, diameter, on=s3d.Frame((back, 1.5, thickness / 2)))
    inner_profile = s3d.poly(
        [
            (front, -13),
            (divide + thickness, -13),
            (divide + thickness, 11),
            (front, 11),
            s3d.arc(center=(front, 1.5), r=9.5, start=90, end=270),
            (front, -13),
        ]
    )
    overlap = thickness / 100
    inner = s3d.at(
        s3d.extrude("inner_lug", inner_profile, thickness + overlap, both=True),
        z=-thickness + overlap / 2,
    )
    pin = s3d.at(
        s3d.extrude("pin", s3d.circle(diameter), thickness + overlap, both=True),
        x=front,
        y=1.5,
        z=-overlap / 2,
    )
    s3d.join(plate, inner, pin)
    s3d.hole(
        plate, 2 * thickness, on=s3d.Frame((divide, 13, thickness / 2), normal=(0, 1, 0)), depth=26
    )
    return s3d.at(plate, rx=90, rz=90)
