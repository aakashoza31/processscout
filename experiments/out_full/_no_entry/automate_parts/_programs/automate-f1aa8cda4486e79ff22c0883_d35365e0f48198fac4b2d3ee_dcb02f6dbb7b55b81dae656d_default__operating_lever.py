import math

import sand3d as s3d


def operating_lever_alone():
    b0 = operating_lever_body()
    return s3d.assembly("operating_lever_alone", b0)


def operating_lever_body():
    return s3d.group(
        "operating_lever_body",
        s3d.transform(operating_lever("operating_lever"), x=0, y=0, z=15, rx=0, ry=0, rz=0),
    )


def operating_lever(
    name,
    length=128.64,
    width=20,
    height=30,
    bar_thickness=12.5,
    bore_d=20,
    bore_depth=7.5,
    end_hole=7.7,
    end_inset=10.11,
    tab_start=-24.94,
    tab_width=10,
    tab_thickness=5.48,
):
    boss_x = -length / 2 + height / 2
    front = width / 2
    back = -width / 4
    bar = s3d.at(
        s3d.extrude(name, s3d.rect(length - height / 2, front - back), bar_thickness, both=True),
        x=height / 4,
        y=(front + back) / 2,
    )
    boss = s3d.at(
        s3d.extrude("boss", s3d.circle(height), front - back, both=True),
        x=boss_x,
        y=(front + back) / 2,
        rx=90,
    )
    bar = s3d.join(bar, boss)
    bar = boss_recess(bar, boss_x, front, bore_d, bore_depth)
    bar = s3d.hole(
        bar, end_hole, on=s3d.Frame((length / 2 - end_inset, (front + back) / 2, bar_thickness / 2))
    )
    bar = latch_tab(bar, tab_start, tab_width, tab_thickness, back, width / 4)
    return bar


def boss_recess(ob, x, front, diameter, depth):
    return s3d.hole(
        ob,
        diameter,
        depth=depth,
        csk=(diameter + depth * 0.8, 90),
        on=s3d.Frame((x, front, 0), normal=(0, 1, 0)),
    )


def latch_tab(ob, start, width, thickness, back, projection):
    tab = s3d.at(
        s3d.extrude("tab", s3d.rect(width, projection), thickness, both=True),
        x=start + width / 2,
        y=back - projection / 2,
    )
    notch = s3d.at(
        s3d.extrude("notch", s3d.rect(width / 4, projection / 2), thickness * 2, both=True),
        x=start + width / 4 + width / 8,
        y=back - projection + projection / 4,
    )
    return s3d.join(ob, s3d.cut(tab, notch))
