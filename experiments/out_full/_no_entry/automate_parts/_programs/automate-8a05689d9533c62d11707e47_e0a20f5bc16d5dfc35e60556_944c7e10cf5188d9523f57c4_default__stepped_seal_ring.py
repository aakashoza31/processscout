import math

import sand3d as s3d


def stepped_seal_ring_alone():
    b0 = stepped_seal_ring_body()
    return s3d.assembly("stepped_seal_ring_alone", b0)


def stepped_seal_ring_body():
    return s3d.group(
        "stepped_seal_ring_body",
        s3d.transform(stepped_seal_ring("stepped_seal_ring"), x=0, y=0, z=1, rx=0, ry=0, rz=0),
    )


def stepped_seal_ring(name, outer_d=22.4, bore_d=15.5, lip_d=17, groove_d=20, height=2):
    outer_r = outer_d / 2
    bore_r = bore_d / 2
    lip_r = lip_d / 2
    groove_r = groove_d / 2
    bottom = -height / 2
    top = height / 2
    groove_bottom = bottom + height / 2
    lip_bottom = groove_bottom
    lip_top = lip_bottom + height / 4
    bore_top = bottom + height * 0.75
    section = [
        (bore_r, bottom),
        (outer_r, bottom),
        (outer_r, top),
        (groove_r, top),
        (groove_r, groove_bottom),
        (lip_r, lip_bottom),
        (lip_r, lip_top),
        (bore_r, bore_top),
    ]
    return s3d.revolve(name, section)
