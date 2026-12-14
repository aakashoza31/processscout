import math

import sand3d as s3d


def case_panel_alone():
    b0 = case_panel_body()
    return s3d.assembly("case_panel_alone", b0)


def case_panel_body():
    return s3d.group(
        "case_panel_body",
        s3d.transform(case_panel("case_panel"), x=0, y=0, z=3, rx=0, ry=0, rz=0),
    )


def case_panel(name, w=102, d=70, t=6):
    panel = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    recess_w = w - 20
    recess_d = d - 16
    recess_depth = 3
    recess = s3d.at(
        s3d.extrude("recess", s3d.rect(recess_w, recess_d, r=3), recess_depth),
        z=t / 2 - recess_depth,
    )
    s3d.cut(panel, recess)
    bore = s3d.at(s3d.cylinder("bore", 6, 30), x=w / 2, z=0, rx=90)
    s3d.cut(panel, bore)
    return panel
