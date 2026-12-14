import math

import sand3d as s3d


def studded_panel_alone():
    b0 = studded_panel_body()
    return s3d.assembly("studded_panel_alone", b0)


def studded_panel_body():
    return s3d.group(
        "studded_panel_body",
        s3d.transform(studded_panel("studded_panel"), x=0, y=0, z=10.44, rx=0, ry=0, rz=0),
    )


def studded_panel(
    name,
    w=241.3,
    d=120.65,
    t=19.21,
    step=9.525,
    tab=38.1,
    pitch=12.065,
    ball=12.06,
    large_ball=12.7,
    large_pitch=13.335,
    dish_z=11.79,
    row_y=21.56,
):
    bottom = -10.43
    outline = s3d.poly([(-w / 2, d / 2), (w / 2, d / 2), (0, -d / 2)])
    base = s3d.at(s3d.extrude(name, outline, t), z=bottom)
    tab_profile = s3d.rect(tab * 2, tab)
    lug = s3d.at(
        s3d.extrude("tab", tab_profile, step),
        x=-d / 2 - large_pitch,
        y=-large_pitch,
        z=bottom,
        rz=-45,
    )
    base = s3d.join(base, lug)
    tool = s3d.at(
        s3d.extrude("recess", tab_profile, t - step),
        x=d / 2 - large_pitch,
        y=large_pitch,
        z=bottom,
        rz=45,
    )
    base = s3d.cut(base, tool)
    base = dimples(base, ball, dish_z, s3d.grid(19, 1, pitch).move(y=d / 2 - pitch))
    base = dimples(base, ball, dish_z, s3d.grid(3, 1, large_pitch).move(x=-d / 2, y=row_y))
    base = dimples(base, ball, dish_z, s3d.grid(1, 2, 0, large_pitch * 2).move(x=-d / 2, y=row_y))
    base = dimples(base, large_ball, dish_z, s3d.grid(3, 1, large_pitch).move(x=-pitch, y=row_y))
    base = dimples(base, large_ball, dish_z, s3d.grid(1).move(x=-pitch, y=row_y - large_pitch))
    return base


def dimples(ob, diameter, height, frames):
    cutter = s3d.at(s3d.sphere("spherical_dimple", diameter), z=height - diameter / 2)
    return s3d.cut(ob, s3d.at(cutter, on=frames))
