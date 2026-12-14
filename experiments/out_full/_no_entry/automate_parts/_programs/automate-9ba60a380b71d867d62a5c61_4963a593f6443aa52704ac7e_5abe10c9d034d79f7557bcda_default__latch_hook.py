import math

import sand3d as s3d


def latch_hook_alone():
    b0 = latch_hook_body()
    return s3d.assembly("latch_hook_alone", b0)


def latch_hook_body():
    return s3d.group(
        "latch_hook_body",
        s3d.transform(latch_hook("latch_hook"), x=0, y=0, z=5.25, rx=0, ry=0, rz=0),
    )


def latch_hook(name, span=10.5, depth=8.5, outer=5, bore=3.5, strap=1, inset=0.5):
    c = (outer - span) / 2
    edge = (span - strap) / 2
    reach = span / 2 - c
    run = depth - inset
    hub = s3d.extrude(name, s3d.circle(outer), depth, both=True)
    hub = s3d.hole(hub, bore)
    hub = s3d.at(hub, x=c, z=c, rx=90)
    upper_web = bar("upper_web", strap, strap, reach, -edge, (depth - strap) / 2, c + reach / 2)
    upper_rail = bar("upper_rail", strap, run, strap, -edge, inset / 2, edge)
    upper_tip = bar("upper_tip", outer, strap, strap, c, -depth / 2 + inset + strap / 2, edge)
    lower_web = bar("lower_web", reach, strap, strap, c + reach / 2, -(depth - strap) / 2, -edge)
    lower_rail = bar("lower_rail", strap, run, strap, edge, -inset / 2, -edge)
    lower_tip = bar("lower_tip", strap, strap, outer, edge, depth / 2 - inset - strap / 2, c)
    return s3d.join(hub, upper_web, upper_rail, upper_tip, lower_web, lower_rail, lower_tip)


def bar(name, width, depth, height, x, y, z):
    return s3d.at(s3d.extrude(name, s3d.rect(width, depth), height, both=True), x=x, y=y, z=z)
