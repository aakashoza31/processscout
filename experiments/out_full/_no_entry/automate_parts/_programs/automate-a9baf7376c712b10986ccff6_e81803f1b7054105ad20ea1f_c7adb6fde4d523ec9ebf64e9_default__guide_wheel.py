import math

import sand3d as s3d


def guide_wheel_alone():
    b0 = guide_wheel_body()
    return s3d.assembly("guide_wheel_alone", b0)


def guide_wheel_body():
    return s3d.group(
        "guide_wheel_body",
        s3d.transform(guide_wheel("guide_wheel"), x=0, y=0, z=5.55, rx=0, ry=0, rz=0),
    )


def guide_wheel(
    name,
    diameter=23.61,
    height=11.1,
    bore_d=5,
    root_d=18.78,
    hub_d=8.5,
    rim_d=16,
    recess_d=13.5,
    land=0.25,
    recess_depth=0.475,
    bevel=0.2,
):
    r = diameter / 2
    root = root_d / 2
    h = height / 2
    floor = h - recess_depth
    flank = r - root
    peak = floor - flank
    hub = hub_d / 2
    rim = rim_d / 2
    recess = recess_d / 2
    upper = [
        (root, 0),
        (r, peak - land),
        (r, peak),
        (root, floor),
        (rim, floor),
        (rim, h - bevel),
        (rim - bevel, h),
        (recess + bevel, h),
        (recess, h - bevel),
        (recess, floor),
        (hub, floor),
        (hub, h - bevel),
        (hub - bevel, h),
        (0, h),
    ]
    lower = [(x, -z) for x, z in reversed(upper)]
    wheel = s3d.revolve(name, lower + upper[1:])
    return axle_bore(wheel, bore_d, bevel)


def axle_bore(wheel, diameter, bevel):
    wheel = s3d.hole(wheel, diameter, on=s3d.bbox(wheel, "+Z"), csk=(diameter + 2 * bevel, 90))
    return s3d.hole(wheel, diameter, on=s3d.bbox(wheel, "-Z"), csk=(diameter + 2 * bevel, 90))
