import math

import sand3d as s3d


def bayonet_lock_ring_alone():
    b0 = bayonet_lock_ring_body()
    return s3d.assembly("bayonet_lock_ring_alone", b0)


def bayonet_lock_ring_body():
    return s3d.group(
        "bayonet_lock_ring_body",
        s3d.transform(bayonet_lock_ring("bayonet_lock_ring"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def bayonet_lock_ring(
    name,
    d=110,
    h=10,
    outer_bore=90.4,
    inner_bore=73.4,
    hole_d=4.5,
    pitch_r=50,
    csk_d=8.96,
    phase=10,
    lug_start=-5,
    upper_sweep=70,
    lower_sweep=30,
):
    body = s3d.extrude(name, s3d.circle(d), h, both=True)
    body = s3d.hole(body, outer_bore)
    upper = lug_sector("upper_lug", inner_bore / 2, outer_bore / 2, lug_start, upper_sweep, h / 2)
    lower = lug_sector("lower_lug", inner_bore / 2, outer_bore / 2, lug_start, lower_sweep, h / 2)
    lower = s3d.at(lower, z=-h / 2)
    body = s3d.join(body, s3d.at(upper, on=s3d.ring(3, 0)), s3d.at(lower, on=s3d.ring(3, 0)))
    return mounting_holes(body, hole_d, csk_d, pitch_r, phase)


def lug_sector(name, ri, ro, start, sweep, height):
    end = start + sweep
    a = math.radians(start)
    b = math.radians(end)
    profile = s3d.poly(
        [
            (ri * math.cos(a), ri * math.sin(a)),
            (ro * math.cos(a), ro * math.sin(a)),
            s3d.arc((0, 0), ro, start=start, end=end),
            (ri * math.cos(b), ri * math.sin(b)),
            s3d.arc((0, 0), ri, start=end, end=start),
        ]
    )
    return s3d.extrude(name, profile, height)


def mounting_holes(body, diameter, countersink, radius, phase):
    return s3d.hole(body, diameter, on=s3d.ring(6, radius, start=phase), csk=(countersink, 90))
