import math

import sand3d as s3d


def bearing_retainer_alone():
    b0 = bearing_retainer_body()
    return s3d.assembly("bearing_retainer_alone", b0)


def bearing_retainer_body():
    return s3d.group(
        "bearing_retainer_body",
        s3d.transform(bearing_retainer("bearing_retainer"), x=0, y=0, z=0.4, rx=0, ry=0, rz=0),
    )


def bearing_retainer(
    name,
    w=23.81,
    d=14.45,
    t=0.79,
    hole_d=1.78,
    inner_d=13.97,
    end_d=5.08,
    hole_x=4.76,
    hole_y=3.57,
    end_angle=28,
):
    r = w / 2
    end_r = end_d / 2
    inner_r = inner_d / 2
    cy = d / 2 - r
    pitch_r = inner_r + end_r
    normal_angle = end_angle - 90
    nx = math.cos(math.radians(normal_angle))
    outer_angle = normal_angle + math.degrees(math.acos((end_r + nx * pitch_r) / r))
    outline = s3d.poly(
        [
            s3d.arc(center=(0, cy), r=r, start=outer_angle, end=180 - outer_angle),
            s3d.arc(center=(-pitch_r, cy), r=end_r, start=270 - end_angle, end=360),
            s3d.arc(center=(0, cy), r=inner_r, start=180, end=0),
            s3d.arc(center=(pitch_r, cy), r=end_r, start=180, end=270 + end_angle),
        ]
    )
    plate = s3d.extrude(name, outline, t, both=True)
    return mounting_holes(plate, hole_d, hole_x, hole_y, pitch_r, cy)


def mounting_holes(plate, diameter, upper_x, upper_y, end_x, end_y):
    s3d.hole(plate, diameter, on=s3d.grid(2, 1, 2 * upper_x, 0, on=s3d.Frame((0, upper_y, 0))))
    s3d.hole(plate, diameter, on=s3d.grid(2, 1, 2 * end_x, 0, on=s3d.Frame((0, end_y, 0))))
    return plate
