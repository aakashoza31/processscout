import math

import sand3d as s3d


def end_cap_ring_alone():
    b0 = end_cap_ring_body()
    return s3d.assembly("end_cap_ring_alone", b0)


def end_cap_ring_body():
    return s3d.group(
        "end_cap_ring_body",
        s3d.transform(end_cap_ring("end_cap_ring"), x=0, y=0, z=3, rx=0, ry=0, rz=0),
    )


def end_cap_ring(name, d=220, bore_d=214, h=6):
    r = d / 2
    lip = bore_d / 2
    inner = (d - 36) / 2
    body = s3d.revolve(
        name, [(inner, -h / 2), (r, -h / 2), (r, h / 6), (lip, h / 6), (lip, h / 2), (inner, h / 2)]
    )
    return body
