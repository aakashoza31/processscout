import math

import sand3d as s3d


def mounting_bracket_alone():
    b0 = mounting_bracket_body()
    return s3d.assembly("mounting_bracket_alone", b0)


def mounting_bracket_body():
    return s3d.group(
        "mounting_bracket_body",
        s3d.transform(mounting_bracket("mounting_bracket"), x=0, y=0, z=25.57, rx=0, ry=0, rz=0),
    )


def mounting_bracket(
    name, foot_d=152.4, bore_d=82.55, hole_d=12.7, pitch=41.27, web_t=9.53, foot_t=12.7, rise=38.1
):
    bottom = -2 * foot_t
    shoulder = -foot_t
    foot = s3d.at(s3d.cylinder(name, foot_d, foot_t), z=bottom)
    foot = base_bore(foot, bore_d, foot_t, shoulder)
    web = conical_web(foot_d, rise, web_t, pitch, shoulder)
    twin = s3d.transform(s3d.copy(web), mirror="y")
    foot = s3d.join(foot, web, twin)
    return cross_bore(foot, hole_d, pitch, web_t)


def base_bore(ob, diameter, thickness, top):
    return s3d.hole(ob, diameter, depth=thickness, on=s3d.Frame((0, 0, top)))


def conical_web(diameter, rise, thickness, pitch, bottom):
    cone = s3d.at(s3d.cone("conical envelope", diameter, rise, d2=diameter - 2 * rise), z=bottom)
    slab = s3d.at(s3d.extrude("web", s3d.rect(diameter, thickness), rise), y=-pitch / 2, z=bottom)
    return s3d.intersect(slab, cone)


def cross_bore(ob, diameter, pitch, thickness):
    return s3d.hole(ob, diameter, on=s3d.Frame((0, -(pitch + thickness) / 2, 0), normal=(0, -1, 0)))
