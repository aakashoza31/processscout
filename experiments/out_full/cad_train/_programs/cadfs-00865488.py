import sand3d as s3d

OUTER_HALF = 10.0
CORNER_RADIUS = 1.5
SLOT_OPEN_HALF = 3.0
SLOT_WIDE_HALF = 6.0
SLOT_SHOULDER = 8.5
SLOT_STEP = 7.0
SLOT_END_HALF = 3.75
SLOT_END = 4.5
LENGTH = 120.0
OFFSET = 25.0

part = s3d.extrude("Extruded_Profile", s3d.rect(2 * OUTER_HALF, 2 * OUTER_HALF, r=CORNER_RADIUS), LENGTH)

def side_cut(turn):
    tool = s3d.extrude("slot cutter", s3d.poly([
        (-SLOT_OPEN_HALF, OUTER_HALF + 1), (SLOT_OPEN_HALF, OUTER_HALF + 1),
        (SLOT_OPEN_HALF, SLOT_SHOULDER), (SLOT_WIDE_HALF, SLOT_SHOULDER),
        (SLOT_WIDE_HALF, SLOT_STEP), (SLOT_END_HALF, SLOT_END),
        (-SLOT_END_HALF, SLOT_END), (-SLOT_WIDE_HALF, SLOT_STEP),
        (-SLOT_WIDE_HALF, SLOT_SHOULDER), (-SLOT_OPEN_HALF, SLOT_SHOULDER)
    ]), LENGTH)
    return s3d.transform(tool, rz=turn)

part = s3d.cut(part, side_cut(0), side_cut(90), side_cut(180), side_cut(270))