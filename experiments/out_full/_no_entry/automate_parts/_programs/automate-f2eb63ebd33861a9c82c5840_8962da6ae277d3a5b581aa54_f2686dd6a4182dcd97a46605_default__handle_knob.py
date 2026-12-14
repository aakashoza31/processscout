import math

import sand3d as s3d


def handle_knob_alone():
    b0 = handle_knob_body()
    return s3d.assembly("handle_knob_alone", b0)


def handle_knob_body():
    return s3d.group(
        "handle_knob_body",
        s3d.transform(handle_knob("handle_knob"), x=0, y=0, z=38.1, rx=0, ry=0, rz=0),
    )


def handle_knob(
    name,
    diameter=44.45,
    height=76.2,
    bore_d=15.88,
    groove_radius=6.35,
    end_diameter=41.25,
    bore_depth=22.23,
):
    r = diameter / 2
    h = height / 2
    bevel = (diameter - end_diameter) / 2
    groove_z = h / 2
    profile = s3d.poly(
        [
            (0, -h),
            (r - bevel, -h),
            (r, -h + bevel),
            (r, -groove_z - groove_radius),
            s3d.arc(center=(r, -groove_z), r=groove_radius, start=270, end=90),
            (r, groove_z - groove_radius),
            s3d.arc(center=(r, groove_z), r=groove_radius, start=270, end=90),
            (r, h - bevel),
            (r - bevel, h),
            (0, h),
        ]
    )
    ob = s3d.revolve(name, profile)
    knob_bore(ob, bore_d, bore_depth)
    return ob


def knob_bore(ob, diameter, depth):
    return s3d.hole(ob, diameter, on=s3d.local(ob, 0, -depth / 2, 0, 90, 0, 0), depth=depth)
