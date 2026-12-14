import sand3d as s3d

OUTER_RADIUS = 12.5
INNER_STEP_RADIUS = 10.5
BORE_RADIUS = 1.75
BASE_DEPTH = 7.0
RIM_DEPTH = 2.0
SLOT_HALF_WIDTH = 15.0
SLOT_INNER_Y = 3.2
SLOT_OUTER_Y = 5.0
NOTCH_HALF_WIDTH = 4.5
NOTCH_INNER_Y = 3.0
NOTCH_OUTER_Y = 10.84

part = s3d.cylinder("Part", 2 * OUTER_RADIUS, BASE_DEPTH)
rim = s3d.tube("Outer rim", 2 * OUTER_RADIUS, 2 * INNER_STEP_RADIUS, RIM_DEPTH)
rim = s3d.at(rim, z=BASE_DEPTH)
s3d.join(part, rim)
s3d.hole(part, 2 * BORE_RADIUS)
slot = s3d.box("Cross slot cutter", 2 * SLOT_HALF_WIDTH, SLOT_OUTER_Y - SLOT_INNER_Y, BASE_DEPTH + RIM_DEPTH + 4)
slot = s3d.at(slot, y=(SLOT_INNER_Y + SLOT_OUTER_Y) / 2, z=-2)
s3d.cut(part, slot)
notch = s3d.box("Notch cutter", 2 * NOTCH_HALF_WIDTH, NOTCH_OUTER_Y - NOTCH_INNER_Y, BASE_DEPTH + RIM_DEPTH + 4)
notch = s3d.at(notch, y=(NOTCH_INNER_Y + NOTCH_OUTER_Y) / 2, z=-2)
s3d.cut(part, notch)