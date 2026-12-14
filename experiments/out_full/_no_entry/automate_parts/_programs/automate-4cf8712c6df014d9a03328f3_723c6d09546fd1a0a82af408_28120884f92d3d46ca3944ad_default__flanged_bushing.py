import math

import sand3d as s3d


def flanged_bushing_alone():
    b0 = flanged_bushing_body()
    return s3d.assembly("flanged_bushing_alone", b0)


def flanged_bushing_body():
    return s3d.group(
        "flanged_bushing_body",
        s3d.transform(flanged_bushing("flanged_bushing"), x=0, y=0, z=9.53, rx=0, ry=0, rz=0),
    )


def flanged_bushing(
    name,
    flange_d=19.05,
    tube_d=7.9,
    tube_l=8.89,
    bore_d=4.7,
    flange_t=1.27,
    end_y=5.2,
    edge_r=0.32,
    flat=8.01,
    tab_h=3.76,
):
    back = end_y - tube_l - 1.5 * flange_t
    front = back + flange_t
    flange = s3d.at(s3d.extrude(name, s3d.circle(flange_d), flange_t), z=back)
    flange_flats(flange, flange_d, flat, flange_t, back)
    raised_tabs(flange, flange_d, flat, flange_t, front, tab_h)
    tube = s3d.at(s3d.cylinder("tube", tube_d, end_y - front), z=front)
    part = s3d.join(flange, tube)
    s3d.fillet(part, edge_r, edges="tube.top")
    s3d.fillet(part, edge_r, edges="tube.bottom")
    s3d.hole(part, bore_d, on=s3d.Frame((0, 0, end_y)), csk=(bore_d + 1.91, 90))
    s3d.hole(part, bore_d, on=s3d.Frame((0, 0, back), normal=(0, 0, -1)), csk=(5 * flange_t, 90))
    tool = s3d.at(s3d.thread("internal thread", 5 * flange_t, tube_l, flange_t), z=end_y - tube_l)
    s3d.cut(part, tool)
    return s3d.transform(s3d.at(part, rx=-90, y=back, z=0), mirror="x")


def flange_flats(ob, diameter, flat, thickness, back):
    tool = s3d.at(
        s3d.box("flat", diameter / 2 - flat + thickness, diameter / 2, thickness * 2),
        x=(flat + diameter / 2 + thickness) / 2,
        y=diameter / 4 + thickness,
        z=back - thickness / 2,
    )
    return s3d.cut(ob, s3d.at(tool, on=s3d.ring(4, 0)))


def raised_tabs(ob, diameter, flat, thickness, front, height):
    profile = s3d.poly(
        [
            (-thickness, -thickness / 2),
            (thickness, -thickness / 2),
            (thickness, height),
            s3d.spline([(thickness, height), (0, height / 2), (-thickness, 0)]),
            (-thickness, -thickness / 2),
        ]
    )
    tab = s3d.extrude("raised tooth", profile, diameter / 2 - flat)
    tab = s3d.at(tab, rx=90, rz=90, x=flat, z=front)
    return s3d.join(ob, s3d.at(tab, on=s3d.ring(4, 0)))
