import math

import sand3d as s3d


def pump_handle_alone():
    b0 = pump_handle_body()
    return s3d.assembly("pump_handle_alone", b0)


def pump_handle_body():
    return s3d.group(
        "pump_handle_body",
        s3d.transform(pump_handle("pump_handle"), x=0, y=0, z=9.53, rx=0, ry=0, rz=0),
    )


def pump_handle(name, length=63.5, width=25.4, t=19.05, tip_d=15.88, big_d=19.05, small_d=9.53):
    heel_y = (width - length) / 2
    tip_y = (length - tip_d) / 2
    outline = handle_outline(width / 2, tip_d / 2, heel_y, tip_y)
    plate = s3d.extrude(name, outline, t, both=True)
    plate = handle_bores(plate, big_d, small_d, heel_y, tip_y)
    return plate


def handle_outline(heel_r, tip_r, heel_y, tip_y):
    angle = math.asin((heel_r - tip_r) / (tip_y - heel_y))
    degrees = math.degrees(angle)
    c = math.cos(angle)
    q = math.sin(angle)
    return s3d.poly(
        [
            (heel_r * c, heel_y + heel_r * q),
            (tip_r * c, tip_y + tip_r * q),
            s3d.arc(center=(0, tip_y), r=tip_r, start=degrees, end=180 - degrees),
            (-heel_r * c, heel_y + heel_r * q),
            s3d.arc(center=(0, heel_y), r=heel_r, start=180 - degrees, end=360 + degrees),
        ]
    )


def handle_bores(plate, big_d, small_d, heel_y, tip_y):
    plate = s3d.hole(plate, big_d, on=(0, heel_y))
    return s3d.hole(plate, small_d, on=(0, tip_y))
