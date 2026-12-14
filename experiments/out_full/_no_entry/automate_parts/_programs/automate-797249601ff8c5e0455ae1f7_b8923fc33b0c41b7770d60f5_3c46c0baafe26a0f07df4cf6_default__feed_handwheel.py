import math

import sand3d as s3d


def feed_handwheel_alone():
    b0 = feed_handwheel_body()
    return s3d.assembly("feed_handwheel_alone", b0)


def feed_handwheel_body():
    return s3d.group(
        "feed_handwheel_body",
        s3d.transform(feed_handwheel("feed_handwheel"), x=0, y=0, z=34.51, rx=0, ry=0, rz=0),
    )


def feed_handwheel(
    name,
    width=45.5,
    thickness=15,
    height=65.15,
    shaft_d=10,
    shaft_length=7,
    shaft_x=-7.36,
    shaft_z=-11.62,
):
    outline = wheel_outline(width, height)
    plate_depth = thickness - shaft_length
    wheel = s3d.at(s3d.extrude(name, outline, plate_depth, both=True), y=-shaft_length / 2, rx=90)
    shaft = s3d.at(
        s3d.cylinder("shaft", shaft_d, shaft_length),
        x=shaft_x,
        y=thickness / 2 - shaft_length,
        z=shaft_z,
        rx=-90,
    )
    return s3d.join(wheel, shaft)


def wheel_outline(w, h):
    return s3d.spline(
        [
            (-0.147 * w, 0.5 * h),
            (-0.32 * w, 0.43 * h),
            (-0.45 * w, 0.23 * h),
            (-0.5 * w, -0.08 * h),
            (-0.44 * w, -0.36 * h),
            (-0.25 * w, -0.49 * h),
            (0.06 * w, -0.47 * h),
            (0.37 * w, -0.32 * h),
            (0.5 * w, -0.15 * h),
            (0.45 * w, 0.06 * h),
            (0.28 * w, 0.29 * h),
            (0.04 * w, 0.46 * h),
        ],
        closed=True,
    )
