import math
import sand3d as s3d


def plunger_mount():
    fixed_mount = fixed_mount_body()
    sliding_carrier = carrier(fixed_mount, "sliding_carrier", x=0.02, y=-6.21, z=46.45)
    return s3d.assembly("plunger_mount", fixed_mount, sliding_carrier)


def carrier(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_carrier = s3d.at(sliding_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_carrier, frame, kind="prismatic", range=(-22.5, 7.7))
    return sliding_carrier


def fixed_mount_body():
    mounting_bracket_piece = mounting_bracket("mounting_bracket_piece")
    mounting_bracket_piece = s3d.transform(mounting_bracket_piece, x=0.02, y=0.04, z=27.08)
    return s3d.group("fixed_mount", mounting_bracket_piece)


def sliding_carrier_body(name):
    piece = plunger(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=0, z=-12, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def plunger(name, shaft_d=16, shaft_l=8, nose_base_d=11, nose_top_d=12, nose_l=16):
    lower = s3d.at(s3d.cylinder("lower", shaft_d, shaft_l), z=-12)
    nose = s3d.at(s3d.cone("nose", nose_top_d, nose_l, d2=nose_base_d), z=-4)
    return s3d.join(lower, nose)


def mounting_bracket(
    name,
    width=18,
    depth=52.5,
    height=54.2,
    sheet=1,
    back_width=15,
    tube_d=7,
    bore_d=5,
    cup_d=18,
    cup_bore=16,
    cup_h=26,
    bend=5,
):
    top = height / 2
    bottom_axis = -top + tube_d / 2 + 0.7
    rear = depth / 2
    shoulder = rear - bend
    stem_y = shoulder - back_width / 2
    cup_y = -6.25
    bend_z = bottom_axis + bend
    flange_front = 6.25
    profile = s3d.poly(
        [
            (flange_front, top),
            (shoulder, top),
            s3d.arc(center=(shoulder, top - bend), r=bend, start=90, end=0),
            (rear, bottom_axis),
            (rear - sheet, bottom_axis),
            (rear - sheet, top - bend),
            s3d.arc(center=(shoulder, top - bend), r=bend - sheet, start=0, end=90),
            (flange_front, top - sheet),
        ]
    )
    plate = s3d.extrude(name, profile, back_width, both=True, on=s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1)))
    web = s3d.at(
        s3d.extrude("web", s3d.rect(2 * sheet, rear - sheet - flange_front), top - sheet - bottom_axis),
        y=(rear - sheet + flange_front) / 2,
        z=bottom_axis,
    )
    path = [(0, -rear, bottom_axis), (0, stem_y, bottom_axis), (0, stem_y, top)]
    pipe = bent_tube("support", path, tube_d, bore_d, bend)
    cup = s3d.at(s3d.cylinder("cup", cup_d, cup_h), y=cup_y, z=bottom_axis - sheet)
    plate = s3d.join(plate, web, pipe, cup)
    plate = cup_hole(plate, cup_bore, cup_y, bottom_axis + cup_h - sheet, cup_h - sheet)
    plate = s3d.hole(plate, bore_d, on=s3d.Frame((0, stem_y, top)), depth=top - bend_z)
    return plate


def bent_tube(name, path, outside, inside, radius):
    tube = s3d.wire(name, path, outside, fillet=radius)
    core = s3d.wire("tube_core", path, inside, fillet=radius)
    return s3d.cut(tube, core)


def cup_hole(ob, diameter, y, z, depth):
    return s3d.hole(ob, diameter, on=s3d.Frame((0, y, z)), depth=depth)
