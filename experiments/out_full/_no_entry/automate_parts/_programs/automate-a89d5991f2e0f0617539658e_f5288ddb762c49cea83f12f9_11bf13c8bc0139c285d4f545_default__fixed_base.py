import math

import sand3d as s3d


def fixed_base_alone():
    b0 = fixed_base_body()
    return s3d.assembly("fixed_base_alone", b0)


def fixed_base_body():
    return s3d.group(
        "fixed_base_body",
        s3d.transform(fixed_base("fixed_base"), x=0, y=0, z=6, rx=0, ry=0, rz=0),
    )


def fixed_base(
    name,
    diameter=240,
    thickness=12,
    rim=2,
    inner_diameter=196,
    hub_diameter=40,
    spoke_width=4,
    boss_diameter=25,
    boss_radius=95,
    recess_diameter=36,
    island_diameter=30,
):
    height = thickness - rim
    roof = s3d.at(s3d.extrude(name, s3d.circle(diameter), rim), z=thickness / 2 - rim)
    outer = annular_rib("rim", diameter, diameter - 2 * rim, height)
    inner = annular_rib("inner", inner_diameter, 2 * boss_radius, height)
    hub = s3d.extrude("hub", s3d.circle(hub_diameter), height)
    ribs = s3d.at(
        s3d.extrude("spoke", s3d.rect(spoke_width, boss_radius), height),
        y=boss_radius / 2,
        on=s3d.ring(4, 0),
    )
    bosses = s3d.at(
        s3d.extrude("boss", s3d.circle(boss_diameter), height), on=s3d.ring(4, boss_radius)
    )
    bridge = s3d.revolve(
        "bridge",
        s3d.poly(
            [
                (inner_diameter / 2, 0),
                (diameter / 2 - rim, 0),
                (diameter / 2 - rim, height),
                (inner_diameter / 2, height),
            ]
        ),
        angle=10,
    )
    bridges = s3d.at(bridge, on=s3d.ring(4, 0, start=40))
    web = s3d.join(outer, inner, hub, ribs, bosses, bridges)
    web = s3d.at(web, z=-thickness / 2)
    roof = s3d.join(roof, web)
    roof = central_recess(roof, recess_diameter, island_diameter, spoke_width, thickness / 2)
    return roof


def annular_rib(name, outer_diameter, inner_diameter, height):
    rib = s3d.extrude(name, s3d.circle(outer_diameter), height)
    return s3d.hole(rib, inner_diameter)


def central_recess(part, diameter, island, depth, top):
    tool = annular_rib("groove", diameter, island, depth)
    return s3d.cut(part, s3d.at(tool, z=top - depth))
