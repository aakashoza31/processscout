import math

import sand3d as s3d


def lead_screw_alone():
    b0 = lead_screw_body()
    return s3d.assembly("lead_screw_alone", b0)


def lead_screw_body():
    return s3d.group(
        "lead_screw_body",
        s3d.transform(lead_screw("lead_screw"), x=0, y=0, z=4.03, rx=0, ry=0, rz=0),
    )


def lead_screw(
    name,
    length=17.45,
    diameter=4.73,
    rear_d=6.3,
    collar_d=7.75,
    shoulder=-1.97,
    collar_x=-0.44,
    collar_t=0.46,
    nut_end=1.87,
    tip_d=1.57,
    tip_l=2.51,
):
    end = length / 2
    rear_end = -end
    tip_start = end - tip_l
    neck_start = 5.175
    neck_end = 5.705
    main = s3d.revolve(
        name,
        s3d.poly(
            [
                (0, rear_end),
                (rear_d / 2, rear_end),
                (rear_d / 2, shoulder),
                (diameter / 2, shoulder),
                (diameter / 2, 4.74),
                (3.86 / 2, neck_start),
                (3.07 / 2, neck_start),
                (3.07 / 2, neck_end),
                (2.06 / 2, tip_start),
                (tip_d / 2, tip_start),
                (tip_d / 2, end),
                (0, end),
            ]
        ),
    )
    main = s3d.at(main, ry=90)
    collar = axial_prism(
        "collar", s3d.circle(collar_d), collar_x - collar_t / 2, collar_x + collar_t / 2
    )
    rear_nut = wrench_nut("rear_nut", rear_d, shoulder, -1.18)
    front_nut = wrench_nut("front_nut", rear_d, 0.2, nut_end)
    main = s3d.join(main, collar, rear_nut, front_nut)
    main = rear_recess(main, rear_end, 3.73, 4.625, 5.31, 0.15)
    pin = axial_prism("inner_pin", s3d.circle(2.01), -6.875, -4.1)
    main = s3d.join(main, pin)
    main = s3d.hole(main, 0.89, on=s3d.Frame((end, 0, 0), normal=(1, 0, 0)), depth=2.03)
    tool = s3d.at(
        s3d.extrude("flat", s3d.rect(neck_start - nut_end, rear_d), rear_d, both=True),
        x=(neck_start + nut_end) / 2,
        y=1.95 + rear_d / 2,
    )
    main = s3d.cut(main, tool)
    return main


def axial_prism(name, profile, start, end):
    return s3d.at(s3d.extrude(name, profile, end - start, both=True), ry=90, x=(start + end) / 2)


def wrench_nut(name, flats, start, end):
    ob = axial_prism(name, s3d.polygon(6, flats * 2 / (3**0.5)), start, end)
    return s3d.transform(ob, rx=30)


def rear_recess(ob, end, diameter, depth, entry_d, entry_depth):
    return s3d.hole(
        ob,
        diameter,
        on=s3d.Frame((end, 0, 0), normal=(-1, 0, 0)),
        depth=depth,
        cbore=(entry_d, entry_depth),
    )
