import math
import sand3d as s3d


def telescoping_retrieval_hook():
    fixed_pole_section = fixed_pole_section_body()
    outer_tube_carriage = pole_extension(fixed_pole_section, "outer_tube_carriage", x=173.66, y=7.4, z=146.5, ry=-90)
    grip_carriage = hand_grip(fixed_pole_section, "grip_carriage", x=-122.35, y=7.4, z=146.5, ry=-90)
    return s3d.assembly("telescoping_retrieval_hook", fixed_pole_section, outer_tube_carriage, grip_carriage)


def pole_extension(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    outer_tube_carriage = s3d.at(outer_tube_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", outer_tube_carriage, frame, kind="prismatic", range=(-144.1, 491.4))
    return outer_tube_carriage


def hand_grip(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    grip_carriage = s3d.at(grip_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", grip_carriage, frame, kind="prismatic", range=(-683, 130.2))
    return grip_carriage


def fixed_pole_section_body():
    inner_tube_piece = inner_tube("inner_tube_piece")
    inner_tube_piece = s3d.transform(inner_tube_piece, x=-98.21, y=7.4, z=146.5)
    mounting_hook_1 = mounting_hook("mounting_hook_1")
    mounting_hook_1 = s3d.transform(mounting_hook_1, x=249.86, y=-9.08, z=34.46)
    end_hook_1 = end_hook("end_hook_1")
    end_hook_1 = s3d.transform(end_hook_1, x=-403.86, y=7.4, z=155.07, rz=180)
    mounting_hook_2 = mounting_hook("mounting_hook_2")
    mounting_hook_2 = s3d.transform(mounting_hook_2, x=-149.01, y=-9.08, z=31.01)
    end_hook_2 = end_hook("end_hook_2")
    end_hook_2 = s3d.transform(end_hook_2, x=403.88, y=7.4, z=155.07)
    return s3d.group("fixed_pole_section", inner_tube_piece, mounting_hook_1, end_hook_1, mounting_hook_2, end_hook_2)


def outer_tube_carriage_body(name):
    piece = outer_tube(f"{name}_piece")
    piece = s3d.transform(piece, ry=90)
    return s3d.group(name, piece)


def grip_carriage_body(name):
    piece = grip_sleeve(f"{name}_piece")
    piece = s3d.transform(piece, z=154.05, ry=90)
    return s3d.group(name, piece)


def inner_tube(name, length=203.32, diameter=50.92):
    outer = s3d.at(s3d.cylinder(name, diameter, length), ry=90, x=-length / 2)
    bore = s3d.at(s3d.cylinder("main_bore", 47.62, length), ry=90, x=-length / 2)
    s3d.cut(outer, bore)
    step = s3d.at(s3d.cylinder("step_bore", 49.21, 6.35), ry=90, x=-95.255)
    s3d.cut(outer, step)
    radial = s3d.at(s3d.cylinder("radial_bore", 19.05, 6.35), x=-50.8, z=-25.4)
    s3d.cut(outer, radial)
    slot = s3d.at(s3d.box("slot", 170, 3, 24), x=-16, z=-40)
    s3d.cut(outer, slot)
    return outer


def outer_tube(name, length=254, diameter=47.62, bore_d=44.45, port_d=19.05):
    tube = s3d.extrude(name, s3d.circle(diameter), length, both=True, on=s3d.Frame(normal=(1, 0, 0)))
    s3d.hole(tube, bore_d, on=s3d.Frame(normal=(1, 0, 0)))
    s3d.hole(tube, port_d, depth=6.35, on=s3d.Frame((76.2, 0, -23.81), normal=(0, 0, 1)))
    return tube


def mounting_hook(
    name,
    width=25.4,
    depth=58.39,
    height=62.1,
    stem_width=12.7,
    edge_radius=5.08,
    flange_thickness=6.35,
    bore_d=15.88,
    crown_d=19.05,
    lip_d=22.23,
    slot_width=3.175,
):
    cy = depth / 2 - width / 2
    bend_y = cy - crown_d
    bend_z = -3.55
    flange_z = 15.16
    crown_z = flange_z + flange_thickness
    top_z = height / 2
    part = hook_body(name, stem_width, crown_d, edge_radius, bend_y, bend_z, flange_z)
    flange = s3d.at(s3d.cylinder("flange", width, flange_thickness), y=cy, z=flange_z)
    part = s3d.join(part, flange)
    fingers = retaining_crown(crown_d, lip_d, bore_d, slot_width, top_z - crown_z, flange_thickness)
    return s3d.join(part, s3d.at(fingers, y=cy, z=crown_z))


def hook_body(name, thickness, bend_radius, radius, cy, cz, top):
    path = s3d.arc(r=bend_radius, start=-180, end=0)
    hook = s3d.sweep(name, s3d.rect(thickness, thickness, r=radius), path)
    hook = s3d.fillet(hook, radius, edges="start")
    stem = s3d.at(s3d.extrude("stem", s3d.rect(thickness, thickness, r=radius), top - cz), y=cy + bend_radius, z=cz)
    hook = s3d.at(hook, rx=90, rz=90, y=cy, z=cz)
    return s3d.join(hook, stem)


def retaining_crown(d, lip, bore, gap, height, straight):
    crown = s3d.cylinder("crown", d, straight)
    barb = s3d.at(s3d.cone("barb", lip, height - straight, d2=d), z=straight)
    crown = s3d.join(crown, barb)
    crown = s3d.hole(crown, bore)
    cutter = s3d.extrude("slot", s3d.rect(lip * 2, gap), height)
    cross = s3d.transform(s3d.copy(cutter), rz=90)
    return s3d.cut(crown, cutter, cross)


def grip_sleeve(
    name, length=76.2, diameter=53.98, bore_d=50.8, rib_d=3.17, collar_d=57.15, collar_length=73.03, rib_count=20
):
    sleeve = s3d.extrude(name, s3d.circle(diameter), length, both=True)
    sleeve = add_grip_lands(sleeve, diameter, rib_d, collar_length, rib_count)
    collar = s3d.at(s3d.cylinder("end_ring", collar_d, rib_d), z=length / 2 - rib_d)
    collar = s3d.fillet(collar, rib_d / 2 * 0.99, edges="top")
    other = s3d.transform(s3d.copy(collar), mirror="z")
    sleeve = s3d.join(sleeve, collar, other)
    sleeve = s3d.hole(sleeve, bore_d)
    return s3d.at(sleeve, ry=90)


def add_grip_lands(ob, diameter, rib_d, length, count):
    land = s3d.extrude("land", s3d.rect(rib_d * 2, rib_d, r=rib_d / 2 * 0.99), length, both=True)
    land = s3d.at(land, y=diameter / 2)
    lands = s3d.at(land, on=s3d.ring(count, 0, start=180 / count))
    return s3d.join(ob, lands)


def end_hook(name, w=81.76, d=55.02, h=72.16, flange_d=50.8, flange_t=6.35, hook_t=12.7, round_r=5.08):
    root_x = -24.73
    axis_z = -8.57
    flange = s3d.at(s3d.cylinder(name, flange_d, flange_t), x=root_x - flange_t, z=axis_z, ry=90)
    s3d.fillet(flange, flange_t / 4, edges="top")
    hook = hook_outline("hook", root_x, hook_t, round_r)
    rear = retaining_ring("rear", bore=38.1, shaft=44.45, lip=47.63, length=9.78, straight=6.35, gap=3.17)
    rear = s3d.at(rear, x=-w / 2, z=axis_z, ry=90)
    web = s3d.loft(
        "web",
        s3d.station(root_x - 1, 32, hook_t, x=2, n=4),
        s3d.station(-21, 24, hook_t, x=-1, n=4),
        s3d.station(-12, 21, hook_t, x=-6.5, n=4),
        s3d.station(-4, hook_t, hook_t, x=-16, n=4),
    )
    s3d.at(web, ry=90)
    return s3d.join(flange, hook, rear, web)


def retaining_ring(name, bore, shaft, lip, length, straight, gap):
    ob = s3d.revolve(
        name,
        s3d.poly(
            [(bore / 2, 0), (lip / 2, 0), (shaft / 2, length - straight), (shaft / 2, length), (bore / 2, length)]
        ),
    )
    tool = s3d.extrude("split", s3d.rect(lip - bore, gap), length, both=True)
    tool = s3d.at(tool, on=s3d.ring(4, (lip + bore) / 4, start=90), z=length / 2)
    return s3d.cut(ob, tool)


def hook_outline(name, root_x, t, r):
    path = s3d.spline(
        [
            (root_x - 1, 0, 0),
            (-18, 0, 3),
            (-9, 0, 9),
            (-3.9, 0, 16.62),
            (3.85, 0, 25.07),
            (13.37, 0, 27.62),
            (22.9, 0, 25.07),
            (29.87, 0, 18.1),
            (32.42, 0, 8.57),
            (32.42, 0, 2.26),
        ],
        tangents=((1, 0, 0), (0, 0, -1)),
    )
    ob = s3d.sweep(name, s3d.rect(t, t, r=r), path)
    cap = s3d.at(s3d.sphere("tip", t), x=32.42, z=2.26 - t / 2)
    return s3d.join(ob, cap)
