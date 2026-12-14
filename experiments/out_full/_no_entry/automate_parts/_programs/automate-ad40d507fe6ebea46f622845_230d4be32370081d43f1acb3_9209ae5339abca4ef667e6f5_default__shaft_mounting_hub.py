import math

import sand3d as s3d


def shaft_mounting_hub_alone():
    b0 = shaft_mounting_hub_body()
    return s3d.assembly("shaft_mounting_hub_alone", b0)


def shaft_mounting_hub_body():
    return s3d.group(
        "shaft_mounting_hub_body",
        s3d.transform(shaft_mounting_hub("shaft_mounting_hub"), x=0, y=0, z=9.5, rx=0, ry=0, rz=0),
    )


def shaft_mounting_hub(
    name, d=19, t=5, bolt_d=2.26, bolt_r=6.35, center_d=4, cross_d=2.5, cross_depth=7.5
):
    hub = s3d.at(s3d.extrude(name, s3d.circle(d), t, both=True), rx=90)
    front = s3d.Frame((0, -t / 2, 0), normal=(0, -1, 0))
    back = s3d.Frame((0, t / 2, 0), normal=(0, 1, 0))
    pattern_front = s3d.ring(4, bolt_r, start=45, on=front)
    pattern_back = s3d.ring(4, bolt_r, start=45, on=back)
    s3d.hole(hub, bolt_d, on=pattern_front, csk=(bolt_d + 1, 90))
    s3d.hole(hub, bolt_d, on=pattern_back, csk=(bolt_d + 1, 90))
    s3d.hole(hub, center_d, on=front, csk=(4.4, 90))
    s3d.hole(hub, center_d, on=back, csk=(4.4, 90))
    cross_tool = s3d.at(s3d.cylinder("cross bore", cross_d, cross_depth), z=d / 2)
    cross_tool = s3d.at(cross_tool, rx=180)
    return s3d.cut(hub, cross_tool)
