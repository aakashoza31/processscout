import math

import sand3d as s3d


def coil_alone():
    b0 = coil_body()
    return s3d.assembly("coil_alone", b0)


def coil_body():
    return s3d.group(
        "coil_body",
        s3d.transform(coil("coil"), x=0, y=0, z=75, rx=0, ry=0, rz=0),
    )


def coil(name, outer_d=150, bore_d=86, width=34.8, span=175, tab_t=0.05):
    offset = (span - outer_d) / 2
    body = s3d.extrude(name, s3d.circle(outer_d), width, both=True)
    s3d.hole(body, bore_d)
    body = s3d.transform(body, rx=90, x=-offset)
    tab_length = span - outer_d / 2
    tab = s3d.extrude("tangent_tab", s3d.rect(tab_length, width), tab_t, both=True)
    tab = s3d.at(tab, x=-offset + tab_length / 2, z=(outer_d - tab_t) / 2)
    return s3d.join(body, tab)
