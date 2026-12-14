import math

import sand3d as s3d


def cabinet_alone():
    b0 = cabinet_body()
    return s3d.assembly("cabinet_alone", b0)


def cabinet_body():
    return s3d.group(
        "cabinet_body",
        s3d.transform(cabinet("cabinet"), x=0, y=0, z=125, rx=0, ry=0, rz=0),
    )


def cabinet(
    name,
    w=120,
    d=130,
    h=250,
    front_step=10,
    cheek=15,
    relief_d=52,
    bore_d=10,
    tab_w=5,
    tab_h=20,
    tab_x=34,
    tab_top=4,
):
    body = s3d.at(s3d.extrude(name, s3d.rect(w, d - front_step), h, both=True), y=-front_step / 2)
    side_reliefs(body, w, cheek, relief_d)
    cross_bore(body, w - 2 * cheek, bore_d)
    tab = s3d.at(
        s3d.box("tab", tab_w, front_step, tab_h),
        x=tab_x,
        y=d / 2 - front_step / 2,
        z=h / 2 - tab_top - tab_h,
    )
    return s3d.join(body, tab)


def side_reliefs(body, width, depth, diameter):
    s3d.hole(
        body, diameter, depth=depth, on=s3d.Frame((width / 2, 50.33, -121.03), normal=(1, 0, 0))
    )
    s3d.hole(
        body, diameter, depth=depth, on=s3d.Frame((-width / 2, 50.47, -119.99), normal=(-1, 0, 0))
    )


def cross_bore(body, length, diameter):
    s3d.hole(
        body, diameter, depth=length, on=s3d.Frame((length / 2, 43.14, -112.23), normal=(1, 0, 0))
    )
