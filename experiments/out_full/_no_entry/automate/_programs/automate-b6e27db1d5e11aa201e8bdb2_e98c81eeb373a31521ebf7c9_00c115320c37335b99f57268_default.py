import math
import sand3d as s3d


def adjustable_mounting_bracket():
    moving_carriage = moving_carriage_body()
    fixed_support = mounting_plate(moving_carriage, "fixed_support", y=1, z=25.42)
    return s3d.assembly("adjustable_mounting_bracket", moving_carriage, fixed_support, fixed_support=fixed_support)


def mounting_plate(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    fixed_support = s3d.at(fixed_support_body(name), on=frame)
    s3d.joint(f"{name}_slide", fixed_support, frame, kind="prismatic", range=(-5.3, 5.3))
    return fixed_support


def moving_carriage_body():
    sliding_clamp_piece = sliding_clamp("sliding_clamp")
    sliding_clamp_piece = s3d.transform(sliding_clamp_piece, x=0, y=0.5, z=23.3, rx=0, ry=0, rz=0)
    return s3d.group("moving_carriage", sliding_clamp_piece)


def fixed_support_body(name):
    perforated_backplate_piece = perforated_backplate(f"{name}_piece")
    perforated_backplate_piece = s3d.transform(perforated_backplate_piece, x=0, y=-1.5, z=1.07, rx=0, ry=0, rz=0)
    return s3d.group(name, perforated_backplate_piece)


def sliding_clamp(
    name,
    w=23.09,
    t=3.09,
    h=14.25,
    pitch=1,
    tooth_depth=0.75,
    front=0.5,
    rail_h=3.25,
    bore=3.1,
    hole_pitch=16,
    notch=4,
):
    height = h - 0.25
    width = w - 0.09
    rear = -(t - 0.09) / 2
    root = rear + tooth_depth
    plate = s3d.at(s3d.extrude(name, s3d.rect(width, front - root), height, both=True), y=(front + root) / 2)
    plate = back_teeth(plate, width, height, pitch, root, tooth_depth)
    rail_depth = -rear - front
    rail = s3d.extrude("rail", s3d.rect(rail_h, rail_depth, r=0.25), width, both=True)
    rail = s3d.at(rail, ry=90, y=front + rail_depth / 2)
    plate = s3d.join(plate, rail)
    return clamp_holes(plate, bore, hole_pitch, notch, rear)


def back_teeth(ob, width, height, pitch, root, depth):
    profile = s3d.poly(
        [
            (root, -pitch / 2),
            (root - depth, -pitch / 10),
            (root - depth, pitch / 10),
            (root, pitch / 2),
        ]
    )
    tooth = s3d.extrude("tooth", profile, width, both=True, on=s3d.Frame(normal=(1, 0, 0)))
    tooth = s3d.at(tooth, on=s3d.grid(1, round(height / pitch), 0, pitch, on=s3d.Frame(normal=(1, 0, 0))))
    return s3d.join(ob, tooth)


def clamp_holes(ob, bore, pitch, notch, rear):
    back = s3d.Frame((0, rear, 0), normal=(0, -1, 0))
    ob = s3d.hole(ob, bore, on=s3d.grid(2, 1, pitch, on=back), csk=(bore + 0.35, 10))
    ob = s3d.hole(ob, notch, on=s3d.grid(1, 2, 0, pitch, on=back), csk=(notch + 0.35, 10))
    return ob


def perforated_backplate(
    name,
    w=28.08,
    t=3.01,
    h=53.08,
    panel_w=24,
    panel_h=30,
    recess=2,
    pitch=1,
    rib_h=0.75,
    bore_d=9.1,
    bolt_d=3.4,
    bolt_r=8,
    bore_z=12.5,
    slot_l=19,
    slot_d=3.4,
    slot_pitch=16,
):
    shoulder = w / 2 - bolt_r
    outline = s3d.poly(
        [
            (-w / 2, -h / 2),
            (w / 2, -h / 2),
            (w / 2, h / 2 - bolt_r),
            (shoulder, h / 2),
            (-shoulder, h / 2),
            (-w / 2, h / 2 - bolt_r),
        ],
        fillet=t / 2,
    )
    plate = s3d.extrude(name, outline, t, both=True)
    plate = panel_recess(plate, panel_w, panel_h, t, recess, pitch, rib_h, h)
    back = s3d.Frame((0, 0, t / 2))
    s3d.hole(plate, bore_d, on=back.move(y=bore_z))
    s3d.hole(plate, bolt_d, on=s3d.ring(6, bolt_r, start=90, on=back.move(y=bore_z)))
    s3d.pocket(
        plate,
        s3d.slot(slot_l, slot_d),
        on=s3d.grid(2, 1, slot_pitch, on=back.move(y=-h / 2 + panel_h / 2)).turn(rz=90),
    )
    return s3d.at(plate, rx=90)


def panel_recess(plate, width, height, thickness, depth, pitch, rib_h, h):
    front = s3d.Frame((0, -h / 2 + height / 2, -thickness / 2), normal=(0, 0, -1), up=(0, 1, 0))
    s3d.pocket(plate, s3d.rect(width, height), depth=depth, on=front)
    triangle = s3d.poly([(-pitch * 0.4, pitch / 90), (0, -rib_h), (pitch * 0.4, pitch / 90)])
    rib = s3d.extrude("rib", triangle, width, both=True)
    rib = s3d.at(rib, rx=90, rz=90)
    rows = s3d.grid(
        1,
        int(height / pitch),
        0,
        pitch,
        on=s3d.Frame((0, -h / 2 + height / 2, -thickness / 2 + depth)),
    )
    return s3d.join(plate, s3d.at(rib, on=rows))
