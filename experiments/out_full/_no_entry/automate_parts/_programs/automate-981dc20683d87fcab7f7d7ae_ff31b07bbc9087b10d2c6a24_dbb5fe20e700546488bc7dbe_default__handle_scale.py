import math

import sand3d as s3d


def handle_scale_alone():
    b0 = handle_scale_body()
    return s3d.assembly("handle_scale_alone", b0)


def handle_scale_body():
    return s3d.group(
        "handle_scale_body",
        s3d.transform(handle_scale("handle_scale"), x=0, y=0, z=2.44, rx=0, ry=0, rz=0),
    )


def handle_scale(name, w=137.29, d=37.4, t=4.88):
    outline = scale_outline(w, d)
    plate = s3d.extrude(name, outline, t, both=True)
    return fixing_holes(plate, small_d=2.36, large_d=4.75, y=-2.88, small_x=-65.5, large_x=-59.12)


def scale_outline(w, d):
    # Circular reliefs from the CAD: upper neck, finger notch, belly and butt.
    upper_center = (-32.76, 80.66)
    upper_r = 131.67 / 2
    notch_center = (-43.25, -25.94)
    notch_r = 31.37 / 2
    belly_center = (10.36, -129.78)
    belly_r = 242.09 / 2
    butt_center = (41.54, 3.75)
    butt_r = 56.21 / 2
    upper_start = math.degrees(math.atan2(d / 2 - upper_center[1], -57 - upper_center[0]))
    notch_start = 146
    notch_end = 42
    belly_start = 110
    belly_end = math.degrees(math.asin((-d / 2 - belly_center[1]) / belly_r))
    butt_start = math.degrees(math.atan2(-d / 2 - butt_center[1], 58 - butt_center[0]))
    butt_end = math.degrees(math.acos((w / 2 - butt_center[0]) / butt_r))
    return s3d.poly(
        [
            (-w / 2, -5.7),
            (-w / 2, 7),
            (-57, d / 2),
            s3d.arc(center=upper_center, r=upper_r, start=upper_start, end=-90),
            (58, 14.82),
            (w / 2, 3.75),
            (w / 2, -3.68),
            s3d.arc(center=butt_center, r=butt_r, start=-butt_end, end=butt_start),
            s3d.arc(center=belly_center, r=belly_r, start=belly_end, end=belly_start),
            s3d.arc(center=notch_center, r=notch_r, start=notch_end, end=notch_start),
            (-59.12, -17),
            (-w / 2, -5.7),
        ]
    )


def fixing_holes(plate, small_d, large_d, y, small_x, large_x):
    plate = s3d.hole(plate, small_d, on=(small_x, y))
    return s3d.hole(plate, large_d, on=(large_x, y))
