import math

import sand3d as s3d


def earcup_mount_alone():
    b0 = earcup_mount_body()
    return s3d.assembly("earcup_mount_alone", b0)


def earcup_mount_body():
    return s3d.group(
        "earcup_mount_body",
        s3d.transform(earcup_mount("earcup_mount"), x=0, y=0, z=9.08, rx=0, ry=0, rz=0),
    )


def earcup_mount(
    name,
    w=77.22,
    d=80.72,
    inner_d=60.96,
    band_h=8.13,
    lip=0.79,
    end_d=10.16,
    handle_d=11.68,
    handle_l=33.01,
    cy=-35.28,
    base_z=0.77,
    handle_z=-3.2,
    neck_y=9.88,
    pin_d=6.35,
    pin_pitch=60.33,
    blend=1.27,
):
    ri = inner_d / 2
    ro = w / 2
    profile = [
        (ri, base_z),
        (ro, base_z),
        (ro, base_z + lip),
        (ro - lip * 2, base_z + lip * 3),
        (ri + lip * 3, base_z + band_h - lip),
        (ri, base_z + band_h),
    ]
    band = s3d.at(s3d.revolve(name, profile, angle=180), y=cy)
    ends = rounded_ends(profile, ri, ro, cy, end_d, base_z + band_h - end_d / 2)
    handle = s3d.at(s3d.cylinder("handle", handle_d, handle_l), y=d / 2, z=handle_z, rx=90)
    neck = neck_transition(handle_d, cy + ri, neck_y, base_z, base_z + band_h, handle_z, blend, lip)
    pin = s3d.at(
        s3d.sphere("pivot", pin_d), x=pin_pitch / 2, y=cy, z=base_z + band_h / 2 - pin_d / 2
    )
    twin = s3d.transform(s3d.copy(pin), mirror="x")
    return s3d.join(band, ends, handle, neck, pin, twin)


def rounded_ends(profile, ri, ro, cy, diameter, height):
    ring_body = s3d.at(s3d.revolve("end", profile), y=cy)
    cap_tool = s3d.at(
        s3d.extrude("end_round", s3d.circle(diameter), ro - ri, both=True),
        x=(ro + ri) / 2,
        y=cy,
        z=height,
        ry=90,
    )
    cap = s3d.intersect(ring_body, cap_tool)
    return s3d.join(cap, s3d.transform(s3d.copy(cap), mirror="x"))


def neck_transition(width, start, end, bottom, top, handle_z, blend, lip):
    low = handle_z - width / 2
    high = handle_z + width / 2
    ramp = end - width / 2 - lip
    outline = s3d.poly(
        [
            (start, bottom),
            (start, top),
            (blend, top - lip),
            (end - blend, high),
            (end + width / 2, high),
            (end + width / 2, low),
            (ramp + bottom - low, low),
            (ramp, bottom),
        ],
        fillet=blend,
    )
    neck = s3d.extrude("neck", outline, width, both=True)
    neck = s3d.fillet(neck, blend, edges="top bottom")
    return s3d.at(neck, rx=90, rz=90)
