import sand3d as s3d

HALF_WIDTH = 10.0
LENGTH = 500.0
SLOT_MOUTH_WIDTH = 0.5
SLOT_NECK_DEPTH = 1.9
SLOT_CAVITY_WIDTH = 5.0
SLOT_CAVITY_DEPTH = 3.0
BORE_RADIUS = 2.5
CUT_MARGIN = 1.0

body = s3d.box("Extrusion", 2 * HALF_WIDTH, 2 * HALF_WIDTH, LENGTH)

mouth_offset = HALF_WIDTH - SLOT_NECK_DEPTH / 2
cavity_offset = HALF_WIDTH - SLOT_CAVITY_DEPTH / 2
mouth = s3d.box("Slot mouth", SLOT_MOUTH_WIDTH, SLOT_NECK_DEPTH + CUT_MARGIN, LENGTH)
cavity = s3d.box("Slot cavity", SLOT_CAVITY_WIDTH, SLOT_CAVITY_DEPTH, LENGTH)
for_tool = s3d.at(mouth, y=mouth_offset)
back_tool = s3d.at(s3d.copy(mouth), y=-mouth_offset)
side_tool = s3d.at(s3d.copy(mouth), x=mouth_offset, rz=90)
other_side_tool = s3d.at(s3d.copy(mouth), x=-mouth_offset, rz=90)
cavity_tool = s3d.at(cavity, y=cavity_offset)
other_cavity_tool = s3d.at(s3d.copy(cavity), y=-cavity_offset)
rotated_cavity = s3d.at(s3d.copy(cavity), x=cavity_offset, rz=90)
other_rotated_cavity = s3d.at(s3d.copy(cavity), x=-cavity_offset, rz=90)
s3d.cut(body, for_tool, back_tool, side_tool, other_side_tool, cavity_tool, other_cavity_tool, rotated_cavity, other_rotated_cavity)
s3d.hole(body, 2 * BORE_RADIUS)
