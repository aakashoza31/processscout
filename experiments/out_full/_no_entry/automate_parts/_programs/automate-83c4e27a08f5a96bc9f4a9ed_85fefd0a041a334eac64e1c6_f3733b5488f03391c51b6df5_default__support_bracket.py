import math

import sand3d as s3d


def support_bracket_alone():
    b0 = support_bracket_body()
    return s3d.assembly("support_bracket_alone", b0)


def support_bracket_body():
    return s3d.group(
        "support_bracket_body",
        s3d.transform(support_bracket("support_bracket"), x=0, y=0, z=42.51, rx=0, ry=0, rz=0),
    )


def support_bracket(
    name,
    w=180,
    d=120,
    h=85.02,
    base_t=10,
    rim=10,
    ledge_h=20,
    front_step=20.8,
    recess_floor=1.39,
    recess_w=100,
    recess_top_w=120,
    radius=3,
):
    low = -h / 2
    deck = low + base_t
    top = h / 2
    front = -d / 2 + rim
    back = d / 2 - rim
    step = front + front_step
    slope_start = step + rim
    slope_end = slope_start + (h - base_t - ledge_h) / math.tan(math.radians(60))
    base = s3d.at(s3d.extrude(name, s3d.rect(w, d, r=radius), base_t), z=low)
    profile = s3d.poly(
        [
            (front, deck),
            (front, deck + ledge_h),
            (slope_start, deck + ledge_h),
            (slope_end, top),
            (back, top),
            (back, deck),
        ]
    )
    wall = s3d.extrude("sloping body", profile, w - 2 * rim, both=True)
    wall = s3d.at(wall, rx=90, rz=90)
    base = s3d.join(base, wall)
    return central_relief(base, step, deck + recess_floor, top, recess_w, recess_top_w, rim)


def central_relief(ob, front, floor, top, width, top_width, rim):
    ramp_start = front + rim + 8.27
    ramp_end = ramp_start + (top - floor) / math.tan(math.radians(60))
    tool = s3d.loft(
        "relief",
        s3d.station(floor, width, ramp_start - front, y=(ramp_start + front) / 2, n=100),
        s3d.station(
            top + rim,
            top_width,
            ramp_end - front + rim / math.tan(math.radians(60)),
            y=(ramp_end + front + rim / math.tan(math.radians(60))) / 2,
            n=100,
        ),
    )
    return s3d.cut(ob, tool)
