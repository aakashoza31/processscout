import math

import sand3d as s3d


def plate_alone():
    b0 = plate_body()
    return s3d.assembly("plate_alone", b0)


def plate_body():
    return s3d.group(
        "plate_body",
        s3d.transform(plate("plate"), x=0, y=0, z=23.95, rx=0, ry=0, rz=0),
    )


def plate(
    name, w=42.81, d=15, h=47.89, pin_d=8, pin_len=10, bore_d=6, corner=5, pitch_radius=21.88
):
    cx = -pitch_radius / 4
    left = cx - pitch_radius / 2
    right = cx + pitch_radius
    rise = pitch_radius * math.sqrt(3) / 2
    outline = s3d.poly(
        [
            s3d.arc(center=(right, 0), r=corner, start=-60, end=60),
            s3d.arc(center=(left, rise), r=corner, start=60, end=180),
            s3d.arc(center=(left, -rise), r=corner, start=180, end=300),
        ]
    )
    body = s3d.at(s3d.extrude(name, outline, d - pin_len), rx=90, y=d / 2)
    add_pins(body, pin_d, pin_len, pitch_radius, cx, d / 2 - (d - pin_len))
    s3d.hole(body, bore_d, depth=d - pin_len, on=s3d.Frame(origin=(cx, d / 2, 0), normal=(0, 1, 0)))
    return body


def add_pins(body, diameter, length, radius, cx, back):
    pins = s3d.at(s3d.cylinder("pin", diameter, length), on=s3d.ring(3, radius))
    pins = s3d.transform(pins, rx=90, x=cx, y=back)
    s3d.join(body, pins)
