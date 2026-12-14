import math

import sand3d as s3d


def inner_drum_flange_alone():
    b0 = inner_drum_flange_body()
    return s3d.assembly("inner_drum_flange_alone", b0)


def inner_drum_flange_body():
    return s3d.group(
        "inner_drum_flange_body",
        s3d.transform(inner_drum_flange("inner_drum_flange"), x=0, y=0, z=51.95, rx=0, ry=0, rz=0),
    )


def inner_drum_flange(
    name,
    outer_d=100,
    inner_d=80,
    bridge_w=24,
    bore_d=14,
    rear=-8.44,
    front=10.56,
    web_back=-5.44,
    web_front=-0.44,
    shoulder=4.56,
    step=2,
    lip=1,
    bend_r=10,
    boss_d=30,
    boss_r=3,
):
    r = inner_d / 2
    rim = s3d.revolve(
        name,
        [
            (r, shoulder),
            (outer_d / 2 - step, shoulder),
            (outer_d / 2 - step, shoulder + step),
            (outer_d / 2, shoulder + step),
            (outer_d / 2, front - lip),
            (r + step, front - lip),
            (r + step, front),
            (r, front),
        ],
    )
    bridge = curved_bridge(
        "bridge",
        r,
        outer_d / 2 - step,
        bore_d / 2,
        boss_d / 2,
        rear,
        web_back,
        web_front,
        shoulder,
        bend_r,
        boss_r,
    )
    slab = s3d.at(
        s3d.extrude("bridge_limits", s3d.rect(bridge_w, outer_d), front - rear, both=True),
        z=(front + rear) / 2,
    )
    s3d.intersect(bridge, slab)
    s3d.join(rim, bridge)
    return s3d.at(rim, rx=-90)


def curved_bridge(name, r, outer_r, hole_r, boss_r, rear, back, face, shoulder, bend, fillet_r):
    root = r - (shoulder - face)
    outer_root = outer_r - bend
    profile = s3d.poly(
        [
            (hole_r, rear),
            (boss_r - fillet_r, rear),
            s3d.arc(center=(boss_r, rear), r=fillet_r, start=180, end=90),
            (outer_root, back),
            s3d.arc(center=(outer_root, shoulder), r=bend, start=270, end=360),
            (r, shoulder),
            s3d.arc(center=(root, shoulder), r=shoulder - face, start=0, end=-90),
            (hole_r, face),
        ]
    )
    return s3d.revolve(name, profile)
