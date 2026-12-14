import math

import sand3d as s3d


def probe_barrel_alone():
    b0 = probe_barrel_body()
    return s3d.assembly("probe_barrel_alone", b0)


def probe_barrel_body():
    return s3d.group(
        "probe_barrel_body",
        s3d.transform(probe_barrel("probe_barrel"), x=0, y=0, z=17.5, rx=0, ry=0, rz=0),
    )


def probe_barrel(name, body_d=6, body_l=25, end_d=5, end_l=5, bore_d=4, pitch=30):
    body = s3d.extrude(name, s3d.circle(body_d), body_l, both=True)
    end = s3d.extrude("end_shaft", s3d.circle(end_d), end_l, both=True)
    ends = [s3d.at(s3d.copy(end), z=-pitch / 2), s3d.at(end, z=pitch / 2)]
    s3d.join(body, ends)
    s3d.hole(body, bore_d, depth=body_l + 2 * end_l)
    return body
