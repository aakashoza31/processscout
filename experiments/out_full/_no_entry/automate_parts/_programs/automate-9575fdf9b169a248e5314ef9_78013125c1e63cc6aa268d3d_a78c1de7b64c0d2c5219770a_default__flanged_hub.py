import math

import sand3d as s3d


def flanged_hub_alone():
    b0 = flanged_hub_body()
    return s3d.assembly("flanged_hub_alone", b0)


def flanged_hub_body():
    return s3d.group(
        "flanged_hub_body",
        s3d.transform(flanged_hub("flanged_hub"), x=0, y=0, z=44.45, rx=0, ry=0, rz=0),
    )


def flanged_hub(
    name, flange_d=88.9, width=55.88, bore_d=38.1, neck_d=56.9, flange_t=12.7, pitch=43.18
):
    flange = s3d.at(
        s3d.extrude("flange", s3d.circle(flange_d), flange_t, both=True), rx=90, y=-pitch / 2
    )
    other = s3d.transform(s3d.copy(flange), mirror="y")
    neck = s3d.at(s3d.extrude("neck", s3d.circle(neck_d), width - 2 * flange_t, both=True), rx=90)
    part = s3d.join(flange, other, neck)
    s3d.hole(part, bore_d, on=s3d.Frame(normal=(0, 1, 0)))
    return part
