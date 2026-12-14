import math

import sand3d as s3d


def spool_alone():
    b0 = spool_body()
    return s3d.assembly("spool_alone", b0)


def spool_body():
    return s3d.group(
        "spool_body",
        s3d.transform(spool("spool"), x=0, y=0, z=35, rx=0, ry=0, rz=0),
    )


def spool(name, flange_d=200, total_h=70, hub_d=56, bore_d=52, flange_t=2):
    gap = total_h - 2 * flange_t
    flange = s3d.extrude("flange", s3d.circle(flange_d), flange_t, both=True)
    upper = s3d.at(s3d.copy(flange), z=gap / 2 + flange_t / 2)
    lower = s3d.at(s3d.copy(flange), z=-gap / 2 - flange_t / 2)
    hub = s3d.extrude("hub", s3d.circle(hub_d), gap, both=True)
    body = s3d.join(upper, lower, hub)
    s3d.hole(body, bore_d)
    return body
