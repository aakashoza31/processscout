import math

import sand3d as s3d


def impeller_alone():
    b0 = impeller_body()
    return s3d.assembly("impeller_alone", b0)


def impeller_body():
    return s3d.group(
        "impeller_body",
        s3d.transform(impeller("impeller"), x=0, y=0, z=17.52, rx=0, ry=0, rz=0),
    )


def impeller(
    name,
    outer_d=137.6,
    hub_d=60,
    bore_d=16.6,
    height=30,
    wall=3,
    vane_t=2.4,
    sweep=36,
    opening=60,
    cutoff=53,
    axis_x=2.83,
    rim_r=1,
):
    hub = s3d.extrude(name, s3d.circle(hub_d), height, both=True)
    hub = s3d.hole(hub, bore_d)
    hub = s3d.fillet(hub, rim_r, edges="top bottom")
    shroud = s3d.revolve(
        "shroud",
        [
            (outer_d / 2 - wall, -height / 2),
            (outer_d / 2, -height / 2),
            (outer_d / 2, height / 2),
            (outer_d / 2 - wall, height / 2),
        ],
        angle=360 - opening,
    )
    shroud = s3d.at(shroud, rz=opening / 2)
    blades = twisted_vanes(outer_d, hub_d, height, vane_t, sweep)
    result = s3d.join(hub, shroud, blades)
    tool = s3d.at(
        s3d.box("opening trim", outer_d, outer_d * 2, height * 2), x=cutoff + outer_d / 2, z=-height
    )
    result = s3d.cut(result, tool)
    return s3d.at(result, x=axis_x)


def twisted_vanes(outer_d, hub_d, height, thickness, sweep):
    profile = s3d.poly(
        [
            (hub_d / 2 - thickness, -thickness / 2),
            (outer_d / 2, -thickness / 2),
            (outer_d / 2, thickness / 2),
            (hub_d / 2 - thickness, thickness / 2),
        ]
    )
    vane = s3d.extrude("vane", profile, height - 2, twist=sweep, both=True)
    vane = s3d.at(vane, rz=-sweep / 2)
    return s3d.at(vane, on=s3d.ring(round(360 / sweep), 0))
