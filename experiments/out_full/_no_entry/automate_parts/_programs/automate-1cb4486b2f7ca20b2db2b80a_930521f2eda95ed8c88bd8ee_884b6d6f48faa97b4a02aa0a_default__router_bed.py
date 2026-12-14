import math

import sand3d as s3d


def router_bed_alone():
    b0 = router_bed_body()
    return s3d.assembly("router_bed_alone", b0)


def router_bed_body():
    return s3d.group(
        "router_bed_body",
        s3d.transform(router_bed("router_bed"), x=0, y=0, z=50.8, rx=0, ry=0, rz=0),
    )


def router_bed(name, w=2438.4, d=1066.8, t=101.6):
    bed = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    recess_w = 600
    recess_d = d / 2 - 83.4
    recess_depth = t / 2 - 30
    recess = s3d.extrude("recess_tool", s3d.rect(recess_w, recess_d), recess_depth)
    recess = s3d.at(recess, x=-819.2, y=(83.4 + d / 2) / 2, z=t / 2 - recess_depth)
    bed = s3d.cut(bed, recess)
    return bed
