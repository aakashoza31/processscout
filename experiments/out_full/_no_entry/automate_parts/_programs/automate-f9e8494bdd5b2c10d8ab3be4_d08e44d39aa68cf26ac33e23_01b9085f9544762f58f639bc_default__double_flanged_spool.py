import math

import sand3d as s3d


def double_flanged_spool_alone():
    b0 = double_flanged_spool_body()
    return s3d.assembly("double_flanged_spool_alone", b0)


def double_flanged_spool_body():
    return s3d.group(
        "double_flanged_spool_body",
        s3d.transform(
            double_flanged_spool("double_flanged_spool"), x=0, y=0, z=32.5, rx=0, ry=0, rz=0
        ),
    )


def double_flanged_spool(name, flange_d=200, flange_t=4, pitch=61, hub_d=80, bore_d=70):
    flange_offset = pitch / 2
    flange = s3d.extrude("flange", s3d.circle(flange_d), flange_t, both=True)
    upper = s3d.at(s3d.copy(flange), z=flange_offset)
    lower = s3d.at(flange, z=-flange_offset)
    hub = s3d.extrude("hub", s3d.circle(hub_d), pitch - flange_t, both=True)
    spool = s3d.join(lower, upper, hub)
    s3d.hole(spool, bore_d)
    return spool
