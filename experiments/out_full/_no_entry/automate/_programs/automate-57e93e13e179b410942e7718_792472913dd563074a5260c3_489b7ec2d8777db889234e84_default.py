import math

import sand3d as s3d


def sliding_sleeve_mechanism():
    fixed_shaft = fixed_shaft_body()
    sleeve_carriage = carriage(fixed_shaft, "sleeve_carriage", x=-3.65, y=-1.28, z=16.51, rx=90, ry=85)
    return s3d.assembly("sliding_sleeve_mechanism", fixed_shaft, sleeve_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_sleeve = s3d.at(sleeve_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_sleeve, frame, kind="prismatic", range=(-85.1, 0))
    s3d.joint(f"{name}_spin", sliding_sleeve, frame, kind="continuous")
    return sliding_sleeve


def fixed_shaft_body():
    guide_shaft_piece = guide_shaft("guide_shaft_piece")
    guide_shaft_piece = s3d.transform(guide_shaft_piece, x=2.67, y=48.25, z=17.06, ry=-5)
    return s3d.group("fixed_shaft", guide_shaft_piece)


def sleeve_carriage_body(name):
    sleeve_carriage_piece = sliding_sleeve(f"{name}_piece")
    sleeve_carriage_piece = s3d.transform(sleeve_carriage_piece, x=-15.15, y=0, z=41.26, rx=-90, rz=180)
    return s3d.group(name, sleeve_carriage_piece)


def guide_shaft(name, shaft_d=25.4, shaft_l=101.6):
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True), rx=90, x=-shaft_d / 4, y=1.27)
    tab = s3d.at(s3d.extrude("tab", s3d.rect(shaft_d * 1.5, 5.08), 5.08, both=True), y=-50.8, z=2.54)
    s3d.join(shaft, tab)
    return shaft


def sliding_sleeve(name, width=60.77, length=115.6, diameter=30.48):
    bore_d = diameter - 5.08
    tube_len = length - 14
    tube_x = -15.15
    tab_t = 7.16
    tube = s3d.extrude("tube", s3d.circle(diameter), tube_len, both=True)
    s3d.hole(tube, bore_d)
    tube = s3d.at(tube, x=tube_x, y=-7, rx=90)
    tab = s3d.extrude("tab", s3d.rect(width - 15.23, 14), tab_t, both=True)
    tab = s3d.at(tab, x=7.62, y=50.8, z=-tab_t / 2)
    s3d.join(tube, tab)
    return tube
