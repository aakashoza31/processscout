import math

import sand3d as s3d


def outer_drum_flange_alone():
    b0 = outer_drum_flange_body()
    return s3d.assembly("outer_drum_flange_alone", b0)


def outer_drum_flange_body():
    return s3d.group(
        "outer_drum_flange_body",
        s3d.transform(outer_drum_flange("outer_drum_flange"), x=0, y=0, z=51.95, rx=0, ry=0, rz=0),
    )


def outer_drum_flange(
    name,
    outer_d=100,
    bore_d=80,
    depth=34,
    strap_w=24,
    wall=5,
    bend=10,
    lip=3,
    pilot_d=14,
    boss_d=30,
):
    front = 18.06
    rear = front - depth
    back = rear + lip
    shoulder = back + bend
    radius = outer_d / 2 - 2
    inner = bore_d / 2
    profile = s3d.poly(
        [
            (0, back),
            (radius - bend, back),
            s3d.arc(center=(radius - bend, shoulder), r=bend, start=-90, end=0),
            (radius, front - lip - 4),
            (inner, front - lip - 4),
            (inner, shoulder),
            s3d.arc(center=(inner - wall, shoulder), r=wall, start=0, end=-90),
            (0, back + wall),
        ]
    )
    strap = s3d.at(s3d.revolve(name, profile), rx=-90)
    clip = s3d.extrude("strap limits", s3d.rect(strap_w, depth * 2), outer_d * 2, both=True)
    strap = s3d.intersect(strap, clip)
    flange = flange_ring(outer_d, bore_d, front, lip)
    s3d.join(strap, flange)
    boss = s3d.at(s3d.cylinder("hub", boss_d, lip), rx=-90, y=rear)
    s3d.join(strap, boss)
    s3d.hole(strap, pilot_d, on=s3d.Frame((0, rear, 0), (0, -1, 0)), depth=lip + wall)
    return strap


def flange_ring(outer_d, bore_d, front, lip):
    ring = s3d.at(s3d.tube("flange", outer_d, bore_d, lip), rx=-90, y=front - lip - 1)
    body = s3d.at(s3d.tube("rim", outer_d - 4, bore_d, lip), rx=-90, y=front - lip * 2 - 1)
    bead = s3d.at(s3d.tube("bead", bore_d + 4, bore_d, 1), rx=-90, y=front - 1)
    return s3d.join(ring, body, bead)
