import math

import sand3d as s3d


def bayonet_coupler_alone():
    b0 = bayonet_coupler_body()
    return s3d.assembly("bayonet_coupler_alone", b0)


def bayonet_coupler_body():
    return s3d.group(
        "bayonet_coupler_body",
        s3d.transform(bayonet_coupler("bayonet_coupler"), x=0, y=0, z=8.5, rx=0, ry=0, rz=0),
    )


def bayonet_coupler(name, d=52, h=17, bore_d=22, lug_d=27, t=2, key_angle=40, key_end=13.52):
    flange = s3d.at(s3d.cylinder(name, d - t, t), z=-h / 2)
    tab = s3d.revolve("tab", [(0, 0), (d / 2, 0), (d / 2, t), (0, t)], angle=10)
    tabs = s3d.at(tab, on=s3d.ring(4, 0, start=-5), z=-h / 2)
    s3d.join(flange, tabs)
    collar = s3d.at(s3d.cylinder("collar", lug_d, h - t), z=-h / 2 + t)
    s3d.join(flange, collar)
    s3d.hole(flange, bore_d)
    cut_keyways(flange, h, key_angle, key_end)
    return flange


def cut_keyways(ob, h, angle, end):
    half_width = end * math.tan(math.radians(angle / 2))
    profile = s3d.poly([(0, 0), (-half_width, end), (half_width, end)])
    tool = s3d.extrude("keyway", profile, h, both=True)
    return s3d.cut(ob, s3d.at(tool, on=s3d.ring(5, 0)))
