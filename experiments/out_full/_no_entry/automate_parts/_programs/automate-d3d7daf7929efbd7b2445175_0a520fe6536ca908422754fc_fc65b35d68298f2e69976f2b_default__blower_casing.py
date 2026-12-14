import math

import sand3d as s3d


def blower_casing_alone():
    b0 = blower_casing_body()
    return s3d.assembly("blower_casing_alone", b0)


def blower_casing_body():
    return s3d.group(
        "blower_casing_body",
        s3d.transform(blower_casing("blower_casing"), x=0, y=0, z=37.67, rx=0, ry=0, rz=0),
    )


def blower_casing(
    name,
    d=66,
    inner=61,
    h=74.65,
    straight=56.95,
    bottom_d=40.53,
    hub_d=23.6,
    core_d=10,
    hub_top=-5.63,
    web_t=4,
    hole_d=5.2,
    pilot_d=3.2,
    port_d=12,
    rim_r=1,
):
    low = -h / 2
    shoulder = h / 2 - rim_r - straight
    rim = h / 2
    wall = (d - inner) / 2
    casing = s3d.revolve(
        name,
        s3d.poly(
            [
                (bottom_d / 2, low),
                (d / 2, shoulder),
                (d / 2, rim),
                (inner / 2, rim),
                (inner / 2, shoulder),
                (bottom_d / 2 - wall, low),
            ]
        ),
    )
    hub_base = hub_top - (hub_d - core_d) / 2 / math.tan(math.radians(24.39))
    hub = s3d.revolve(
        "hub",
        s3d.poly(
            [
                (0, low),
                (core_d / 2, low),
                (core_d / 2, hub_base),
                (hub_d / 2, hub_top),
                (0, hub_top),
            ]
        ),
    )
    casing = s3d.join(casing, hub)
    casing = support_webs(
        casing, core_d / 2, bottom_d / 2, d / 2, low, shoulder, hub_top - web_t / 2, web_t
    )
    casing = hub_holes(casing, hole_d, pilot_d, hub_top, 7.9, 12.36, web_t / 2)
    casing = side_port(casing, port_d, d / 2, 0.37, wall * 2)
    return casing


def support_webs(ob, core_r, bottom_r, outer_r, low, shoulder, top, thickness):
    profile = s3d.poly(
        [(core_r, low), (bottom_r, low), (outer_r, shoulder), (outer_r, top), (core_r, top)]
    )
    web = s3d.extrude("support", profile, thickness, both=True)
    web = s3d.at(web, rx=90)
    frames = s3d.ring(4, 0, start=-9.35)
    ob = s3d.join(ob, s3d.at(web, on=frames))
    rod = s3d.extrude("rounded_support", s3d.circle(thickness), outer_r - core_r)
    rod = s3d.at(rod, ry=90, x=core_r, z=top)
    return s3d.join(ob, s3d.at(rod, on=frames))


def hub_holes(ob, diameter, pilot, top, radius, depth, ledge):
    ob = s3d.hole(
        ob,
        pilot,
        depth=depth + ledge,
        on=s3d.ring(4, radius, start=30.5, on=s3d.Frame((0, 0, top))),
    )
    return s3d.hole(
        ob,
        diameter,
        depth=depth,
        on=s3d.ring(4, radius, start=30.5, on=s3d.Frame((0, 0, top - ledge))),
    )


def side_port(ob, diameter, radius, height, depth):
    frame = s3d.ring(1, radius, start=-99.35, on=s3d.Frame((0, 0, height)))[0]
    frame = frame.turn(ry=90)
    return s3d.hole(ob, diameter, on=frame, depth=depth)
