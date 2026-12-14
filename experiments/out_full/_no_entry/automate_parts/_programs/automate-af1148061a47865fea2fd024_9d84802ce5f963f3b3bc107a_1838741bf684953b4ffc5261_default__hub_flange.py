import math

import sand3d as s3d


def hub_flange_alone():
    b0 = hub_flange_body()
    return s3d.assembly("hub_flange_alone", b0)


def hub_flange_body():
    return s3d.group(
        "hub_flange_body",
        s3d.transform(hub_flange("hub_flange"), x=0, y=0, z=25, rx=0, ry=0, rz=0),
    )


def hub_flange(name, length=25, flange_d=50, bore_d=16, bolt_d=6, hub_d=25):
    flange = s3d.at(s3d.extrude(name, s3d.circle(flange_d), 5, both=True), ry=90, x=10)
    hub = s3d.at(
        s3d.extrude(name + "_hub", s3d.circle(hub_d), length - 5, both=True), ry=90, x=-2.5
    )
    s3d.join(flange, hub)
    s3d.hole(flange, bore_d, depth=length, on=s3d.local(flange, rx=0))
    s3d.hole(flange, bolt_d, depth=5, on=s3d.ring(4, 20).move(x=10).turn(ry=90))
    return flange
