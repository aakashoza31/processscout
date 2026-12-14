import math

import sand3d as s3d


def mounting_disc_alone():
    b0 = mounting_disc_body()
    return s3d.assembly("mounting_disc_alone", b0)


def mounting_disc_body():
    return s3d.group(
        "mounting_disc_body",
        s3d.transform(mounting_disc("mounting_disc"), x=0, y=0, z=330.2, rx=0, ry=0, rz=0),
    )


def mounting_disc(name, diameter=660.4, thickness=1.59, hole_d=22, pair_pitch=48, pair_offset=102):
    disc = s3d.at(s3d.extrude(name, s3d.circle(diameter), thickness, both=True), rx=90)
    side = disc.face("+Y")
    left_frames = s3d.grid(2, 1, pair_pitch, on=side).move(x=-pair_offset)
    right_frames = s3d.grid(2, 1, pair_pitch, on=side).move(x=pair_offset)
    s3d.hole(disc, hole_d, on=left_frames)
    s3d.hole(disc, hole_d, on=right_frames)
    return disc
