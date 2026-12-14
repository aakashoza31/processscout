import math

import sand3d as s3d


def slider_rod_alone():
    b0 = slider_rod_body()
    return s3d.assembly("slider_rod_alone", b0)


def slider_rod_body():
    return s3d.group(
        "slider_rod_body",
        s3d.transform(slider_rod("slider_rod"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def slider_rod(name, diameter=25.4, length=101.6, tab_thickness=2.54, tab_height=5.08):
    shaft = s3d.extrude(name, s3d.circle(diameter), length, both=True)
    shaft = s3d.at(shaft, x=-diameter / 4, y=tab_thickness / 2, rx=90)
    return end_tab(shaft, diameter, length, tab_thickness, tab_height)


def end_tab(shaft, width, length, thickness, height):
    tab = s3d.extrude("end_tab", s3d.rect(width, thickness), height)
    tab = s3d.at(tab, x=width / 4, y=-length / 2)
    return s3d.join(shaft, tab)
