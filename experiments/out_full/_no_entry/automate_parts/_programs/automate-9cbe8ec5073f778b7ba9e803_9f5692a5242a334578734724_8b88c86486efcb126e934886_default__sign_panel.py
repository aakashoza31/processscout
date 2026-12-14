import math

import sand3d as s3d


def sign_panel_alone():
    b0 = sign_panel_body()
    return s3d.assembly("sign_panel_alone", b0)


def sign_panel_body():
    return s3d.group(
        "sign_panel_body",
        s3d.transform(sign_panel("sign_panel"), x=0, y=0, z=117.5, rx=0, ry=0, rz=0),
    )


def sign_panel(name, w=490, t=5, h=235):
    panel = s3d.extrude(name, s3d.rect(w, h, r=t * 1.5), t, both=True)
    s3d.hole(panel, 10, on=s3d.grid(3, 2, 82, 112))
    upper = s3d.at(
        s3d.extrude(
            "upper lettering", s3d.text("Lowering Dumping 3rd function A", 21), t + 2, both=True
        ),
        y=77,
    )
    lower = s3d.at(
        s3d.extrude(
            "lower lettering", s3d.text("Lifting Scooping 3rd function B", 21), t + 2, both=True
        ),
        y=0,
    )
    s3d.cut(panel, upper, lower)
    return s3d.at(panel, rx=90)
