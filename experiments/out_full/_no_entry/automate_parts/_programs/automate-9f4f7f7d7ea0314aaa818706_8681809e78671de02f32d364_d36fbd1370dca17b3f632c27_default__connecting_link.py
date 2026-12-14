import math

import sand3d as s3d


def connecting_link_alone():
    b0 = connecting_link_body()
    return s3d.assembly("connecting_link_alone", b0)


def connecting_link_body():
    return s3d.group(
        "connecting_link_body",
        s3d.transform(connecting_link("connecting_link"), x=0, y=0, z=39.04, rx=0, ry=0, rz=0),
    )


def connecting_link(
    name, thickness=25, large_d=32.09, shoulder_d=51.06, end_d=11.71, blend_d=10, bore_d=23, pin_d=6
):
    crown = (13.04, 23)
    shoulder = (-3.56, 24.35)
    end = (9.16, -33.19)
    left = (-0.73, -28.7)
    right = (17.22, -25.91)
    # Circular arcs in the X-Z outline, from the broad shoulder around the lower eye.
    outline = s3d.poly(
        [
            circle_point(shoulder, shoulder_d / 2, 180),
            s3d.arc(center=shoulder, r=shoulder_d / 2, start=180, end=218),
            circle_point(left, blend_d / 2, 38),
            s3d.arc(center=left, r=blend_d / 2, start=38, end=-24.4),
            s3d.arc(center=end, r=end_d / 2, start=155.6, end=402.1),
            s3d.arc(center=right, r=blend_d / 2, start=222.1, end=160),
            circle_point(crown, large_d / 2, -20),
            s3d.arc(center=crown, r=large_d / 2, start=-20, end=110),
        ]
    )
    plate = s3d.extrude(name, outline, thickness, both=True)
    plate = s3d.hole(plate, bore_d, on=crown)
    plate = s3d.hole(plate, pin_d, on=end)
    plate = s3d.hole(plate, pin_d, on=(-23.64, 18.65))
    return s3d.transform(plate, rx=90)


def circle_point(center, radius, angle):
    a = math.radians(angle)
    return (center[0] + radius * math.cos(a), center[1] + radius * math.sin(a))
