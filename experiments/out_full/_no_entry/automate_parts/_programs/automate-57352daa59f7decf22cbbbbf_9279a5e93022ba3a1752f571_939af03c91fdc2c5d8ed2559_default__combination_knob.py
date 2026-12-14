import math

import sand3d as s3d


def combination_knob_alone():
    b0 = combination_knob_body()
    return s3d.assembly("combination_knob_alone", b0)


def combination_knob_body():
    return s3d.group(
        "combination_knob_body",
        s3d.transform(combination_knob("combination_knob"), x=0, y=0, z=3.9, rx=0, ry=0, rz=0),
    )


def combination_knob(name, diameter=15, height=7.8):
    flange_h = 2.8
    hub_h = height - flange_h
    bore_d = diameter * 0.36
    lower_d = diameter * 0.784
    upper_d = diameter * (10 / 15)
    flange = s3d.at(s3d.cylinder("flange", diameter, flange_h), z=-3.9)
    hub = s3d.at(s3d.cone("hub", lower_d, hub_h, d2=upper_d), z=-1.1)
    s3d.join(flange, hub)
    tab = s3d.at(s3d.box("rim_tab", 1.4, 1.5, 0.5), y=6.8, z=-1.1)
    s3d.join(flange, tab)
    s3d.hole(flange, bore_d, depth=5.7, on=flange.face("-Z"))
    return flange
