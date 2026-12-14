import sand3d as s3d
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 40.0
THICKNESS = 12.0
SHELL_THICKNESS = 2.0
BOSS_DIAMETER = 30.0
SET_SCREW_SLOT_WIDTH = 4.0
SET_SCREW_SLOT_DEPTH = 8.0
SET_SCREW_SLOT_ANGLE = 30.0
GROOVE_DEPTH = 1.5
GROOVE_WIDTH = 2.0

part = s3d.cylinder("Part", OUTER_DIAMETER, THICKNESS)
s3d.hole(part, BOSS_DIAMETER)
s3d.hole(part, INNER_DIAMETER, depth=THICKNESS / 2, on=part.face("top"))
groove = s3d.at(s3d.box("groove cutter", GROOVE_WIDTH, GROOVE_DEPTH, THICKNESS), x=INNER_DIAMETER / 2 - GROOVE_DEPTH / 2)
s3d.cut(part, groove)
slot = s3d.at(s3d.box("set screw slot cutter", THICKNESS, SET_SCREW_SLOT_DEPTH, SET_SCREW_SLOT_WIDTH), x=OUTER_DIAMETER / 2 - SET_SCREW_SLOT_DEPTH / 2)
s3d.cut(part, slot, s3d.transform(s3d.copy(slot), rz=180))