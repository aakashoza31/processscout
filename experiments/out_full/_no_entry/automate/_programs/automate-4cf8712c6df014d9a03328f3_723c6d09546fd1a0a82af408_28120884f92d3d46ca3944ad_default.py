import math
import sand3d as s3d


def adjustable_mount():
    part_b = part_b_body()
    bracket_pivot = swing_bracket(part_b, "bracket_pivot", x=-21.45, y=30.14, z=226.69, rx=90, ry=36.53)
    adjuster_screw = adjustment_screw(part_b, "adjuster_screw", x=-21.45, y=39.35, z=226.69, rx=-90, ry=-53.47)
    return s3d.assembly("adjustable_mount", part_b, bracket_pivot, adjuster_screw)


def swing_bracket(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    bracket_pivot = s3d.at(bracket_pivot_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", bracket_pivot, frame, kind="continuous")
    return bracket_pivot


def adjustment_screw(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    adjuster_screw = s3d.at(adjuster_screw_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", adjuster_screw, frame, kind="prismatic", range=(0, 0.4))
    s3d.joint(f"{name}_spin", adjuster_screw, frame, kind="continuous")
    return adjuster_screw


def part_b_body():
    flanged_bushing_1 = s3d.transform(
        flanged_bushing("flanged_bushing_1"), x=-21.45, y=35.02, z=226.69, rx=0, ry=53.47, rz=180
    )
    machine_screw_1 = s3d.transform(
        machine_screw("machine_screw_1"), x=-17.03, y=-0.19, z=105.79, rx=-90, ry=-6.53, rz=180
    )
    flanged_bushing_2 = s3d.transform(
        flanged_bushing("flanged_bushing_2"), x=-17.03, y=35.02, z=105.79, rx=180, ry=6.53, rz=0
    )
    flanged_bushing_3 = s3d.transform(
        flanged_bushing("flanged_bushing_3"), x=85.46, y=35.02, z=170.07, rx=0, ry=-66.53, rz=180
    )
    machine_screw_3 = s3d.transform(machine_screw("machine_screw_3"), x=85.46, y=-0.19, z=170.07, rx=90, ry=66.53, rz=0)
    return s3d.group(
        "part_b_body", flanged_bushing_1, machine_screw_1, flanged_bushing_2, flanged_bushing_3, machine_screw_3
    )


def bracket_pivot_body(name):
    bracket_pivot_piece = s3d.transform(
        mounting_bracket(f"{name}_piece"), x=58.1, y=-42.32, z=0.32, rx=90, ry=0, rz=-90
    )
    return s3d.group(name, bracket_pivot_piece)


def adjuster_screw_body(name):
    adjuster_screw_piece = s3d.transform(machine_screw(f"{name}_piece"), x=0, y=0, z=-39.54, rx=180, ry=0, rz=0)
    return s3d.group(name, adjuster_screw_piece)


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


def machine_screw(name, shaft_d=6.35, shaft_l=75.25, head_d=14.22):
    shaft = s3d.thread("shaft", shaft_d, shaft_l, 1.25)
    shaft = s3d.transform(shaft, z=-0.96 - shaft_l / 2)
    radius = head_d / 2
    head = s3d.revolve(
        "head",
        [
            (0, 0),
            (radius, 0),
            (radius, 0.84),
            (radius * 0.96, 2.6),
            (radius * 0.72, 4.3),
            (radius * 0.36, 5.4),
            (0, 6.245),
        ],
    )
    head = s3d.transform(head, z=36.66)
    screw = s3d.join(shaft, head)
    screw = s3d.hole(screw, 4.2, depth=3.4, on=s3d.local(screw, 0, 0, 42.1))
    return screw


def mounting_bracket(name, w=220.26, t=19.05, h=233.86):
    sx = w / 210
    sz = h / 224
    outline = s3d.poly(
        [
            (-105 * sx, -89 * sz),
            (-77 * sx, -112 * sz),
            (100 * sx, -43 * sz),
            (105 * sx, -7 * sz),
            (-43 * sx, 112 * sz),
            (-77 * sx, 99 * sz),
        ]
    )
    plate = s3d.extrude(name, outline, t, both=True)
    s3d.hole(plate, 76.2, on=(-16.87, -6.94))
    s3d.hole(plate, 9.53, on=[(-72.36, -76.39), (52.19, -17.42), (71.03, -20.28), (-42.32, 58.1), (-49.27, 75.84)])
    return s3d.at(plate, rx=90)
