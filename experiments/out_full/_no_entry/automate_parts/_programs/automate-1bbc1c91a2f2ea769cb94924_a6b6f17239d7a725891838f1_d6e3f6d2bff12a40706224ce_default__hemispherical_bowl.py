import math

import sand3d as s3d


def hemispherical_bowl_alone():
    b0 = hemispherical_bowl_body()
    return s3d.assembly("hemispherical_bowl_alone", b0)


def hemispherical_bowl_body():
    return s3d.group(
        "hemispherical_bowl_body",
        s3d.transform(
            hemispherical_bowl("hemispherical_bowl"), x=0, y=0, z=51.45, rx=0, ry=0, rz=0
        ),
    )


def hemispherical_bowl(
    name,
    outer_d=196.89,
    inner_d=190.54,
    rim_d=200.7,
    rim_r=4.45,
    sphere_z=47,
    boss_d=38.61,
    bore_d=25.91,
    boss_top=27.95,
    boss_length=74.24,
    bore_depth=50.8,
    lip_t=6.35,
    opening=127,
):
    outer = s3d.at(s3d.sphere(name, outer_d), z=sphere_z - outer_d / 2)
    inner = s3d.at(s3d.sphere("inside", inner_d), z=sphere_z - inner_d / 2)
    bowl = s3d.cut(outer, inner)
    bowl = s3d.split(bowl, s3d.Frame((0, 0, sphere_z)), keep="below")
    rim = s3d.at(s3d.torus("rolled_rim", rim_d, 2 * rim_r), z=sphere_z)
    lip = square_lip(inner_d, lip_t, opening, sphere_z)
    boss = central_boss(boss_d, bore_d, boss_length, bore_depth, boss_top)
    return s3d.join(bowl, rim, lip, boss)


def square_lip(diameter, thickness, opening, top):
    lip = s3d.at(s3d.cylinder("lip", diameter, thickness), z=top - thickness)
    tool = s3d.at(
        s3d.extrude("square_opening", s3d.rect(opening, opening), thickness, taper=-45),
        z=top - thickness,
        rz=45,
    )
    return s3d.cut(lip, tool)


def central_boss(diameter, bore, length, depth, top):
    boss = s3d.at(s3d.cylinder("boss", diameter, length), z=top - length)
    return s3d.hole(boss, bore, depth=depth, on=boss.face("top"))
