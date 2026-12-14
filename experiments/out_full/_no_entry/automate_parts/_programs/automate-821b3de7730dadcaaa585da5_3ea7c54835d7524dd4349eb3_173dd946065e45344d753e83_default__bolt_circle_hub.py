import math

import sand3d as s3d


def bolt_circle_hub_alone():
    b0 = bolt_circle_hub_body()
    return s3d.assembly("bolt_circle_hub_alone", b0)


def bolt_circle_hub_body():
    return s3d.group(
        "bolt_circle_hub_body",
        s3d.transform(bolt_circle_hub("bolt_circle_hub"), x=0, y=0, z=50, rx=0, ry=0, rz=0),
    )


def bolt_circle_hub(name, diameter=120, height=100, bore_d=60, bolt_d=8, bolt_radius=45):
    hub = s3d.extrude(name, s3d.circle(diameter), height, both=True)
    s3d.hole(hub, bore_d)
    drill_bolt_circle(hub, bolt_d, bolt_radius)
    return hub


def drill_bolt_circle(hub, bolt_d, bolt_radius):
    s3d.hole(hub, bolt_d, on=s3d.ring(6, bolt_radius, start=-7.5))
