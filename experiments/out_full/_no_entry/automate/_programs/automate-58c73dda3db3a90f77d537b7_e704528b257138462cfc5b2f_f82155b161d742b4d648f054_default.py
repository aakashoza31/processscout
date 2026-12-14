import math
import sand3d as s3d


def gear_mounting_plate():
    mounting_base = mounting_base_body()
    gear_carriage = gear_assembly(mounting_base, "gear_carriage", x=67.53, y=-67.18, z=3.13)
    return s3d.assembly("gear_mounting_plate", mounting_base, gear_carriage)


def gear_assembly(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    gear_carriage = s3d.at(gear_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", gear_carriage, frame, kind="prismatic", range=(-3.2, 3.2))
    s3d.joint(f"{name}_spin", gear_carriage, frame, kind="continuous")
    return gear_carriage


def mounting_base_body():
    plate_piece = s3d.transform(plate("mounting_base_plate"), z=18.05, rz=-44.85)
    bushing_piece = s3d.transform(bushing("mounting_base_bushing"), x=36.01, y=-35.83, z=8.53, rz=-44.85)
    return s3d.group("mounting_base", plate_piece, bushing_piece)


def gear_carriage_body(name):
    retaining_ring_piece = s3d.transform(retaining_ring(f"{name}_retaining_ring"), y=-0.57, z=-1.05, ry=90, rz=180)
    shaft_piece = s3d.transform(shaft(f"{name}_shaft"), z=12.7, rz=180)
    gear_piece = s3d.transform(gear(f"{name}_gear"), x=0.03, z=25.4, rz=180)
    key_piece = s3d.transform(key(f"{name}_key"), y=-3.17, z=25.4)
    return s3d.group(name, retaining_ring_piece, shaft_piece, gear_piece, key_piece)


def plate(name, length=304.8, width=50.8, thickness=12.7):
    ob = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    bore_small = s3d.grid(2, 1, 0, 20.64).move(x=127)
    s3d.hole(ob, 6.35, on=bore_small)
    s3d.hole(ob, 6.76, on=[(-38.1, 0), (50.8, 0)])
    s3d.hole(ob, 6.76, on=[(-82.55, 0), (95.25, 0)])
    s3d.hole(ob, 6.76, on=(-127, 0))
    s3d.hole(ob, 6.76, on=(6.35, 0))
    cone = s3d.at(s3d.cone("countersink", 14.22, 4.2, d2=6.76), z=2.1)
    ob = s3d.cut(ob, cone)
    return ob


def retaining_ring(
    name,
    thickness=0.64,
    outer_d=7.21,
    bore_d=5.71,
    hole_d=1.04,
    outer_y=-0.71,
    bore_y=-0.57,
    shoulder_y=2.67,
    shoulder_z=2.57,
    ear_y=3.67,
    ear_z=1.08,
    corner_d=1.27,
    hole_y=3.29,
    hole_pitch=1.66,
    gap=0.12,
):
    r = outer_d / 2
    cr = corner_d / 2
    tangent = math.degrees(math.atan2(shoulder_z, shoulder_y - outer_y))
    outline = s3d.poly(
        [
            s3d.arc((outer_y, 0), r, tangent, 360 - tangent),
            s3d.arc((shoulder_y, -shoulder_z), cr, 180 - tangent, 100),
            s3d.arc((ear_y, -ear_z), cr, 280, 360),
            (ear_y + cr, gap / 2),
            s3d.arc((ear_y, ear_z), cr, 0, 80),
            s3d.arc((shoulder_y, shoulder_z), cr, 260, 180 + tangent),
        ]
    )
    body = s3d.extrude(name, outline, thickness, both=True)
    body = bore_and_split(body, bore_d, bore_y, gap, ear_y + cr, thickness)
    s3d.hole(body, hole_d, on=s3d.grid(1, 2, 0, hole_pitch, on=s3d.Frame((hole_y, 0, thickness / 2))))
    return s3d.at(body, rx=90, rz=90)


def bore_and_split(body, diameter, center, gap, tip, thickness):
    s3d.hole(body, diameter, on=s3d.Frame((center, 0, thickness / 2)))
    tool = s3d.extrude("split", s3d.rect(tip - center + gap, gap), thickness * 2, both=True)
    s3d.at(tool, x=(tip + center) / 2)
    return s3d.cut(body, tool)


def shaft(name, d=6.35, length=31.75, relief_d=5.84, relief_z=-13.07, relief_h=0.74, flat_y=1.59, flat_z=9.52):
    core = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.chamfer(core, (d - relief_d) / 2, edges="top bottom", angle=45)
    relief(core, d, relief_d, relief_z, relief_h)
    end_slot(core, d, flat_y, flat_z, length / 2)
    return core


def relief(ob, d, neck_d, z, h):
    tool = s3d.extrude("relief", s3d.circle(d), h, both=True)
    inner = s3d.extrude("inner", s3d.circle(neck_d), h * 2, both=True)
    s3d.cut(tool, inner)
    s3d.cut(ob, s3d.at(tool, z=z))


def end_slot(ob, d, half_width, bottom, top):
    tool = s3d.box("slot", half_width * 2, d, top - bottom)
    s3d.cut(ob, s3d.at(tool, y=half_width + d / 2, z=bottom))


def gear(name, teeth=25, module=1.016, width=6.35, bore=6.35, key_depth=4.76, axis_x=0.03):
    part = s3d.gear(name, teeth, module, width, bore=bore)
    part = s3d.at(part, x=axis_x, z=-width / 2, rz=180)
    keyway(part, bore / 2, key_depth, axis_x)
    return part


def keyway(part, key_width, reach, axis_x):
    return s3d.pocket(part, s3d.rect(key_width, reach), on=s3d.bbox(part, "+Z").move(x=axis_x, y=reach / 2))


def key(name):
    return s3d.extrude(name, s3d.rect(3.18, 3.18), 6.35, both=True)


def bushing(name):
    ob = s3d.extrude(name, s3d.circle(12.7), 6.35, both=True)
    s3d.hole(ob, 6.6)
    return s3d.at(ob)
