import sand3d as s3d

OUTER_DIAMETER = 80.0
THICKNESS = 20.0
INSERT_DIAMETER = 10.0
INSERT_LENGTH = 12.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 30.0
SLOT_DEPTH = 10.0
CLEARANCE = 2.0
CHAMFER_DISTANCE = 1.0

part = s3d.cylinder("Part", OUTER_DIAMETER, THICKNESS)
boss = s3d.at(s3d.cylinder("boss", INSERT_DIAMETER, INSERT_LENGTH), z=THICKNESS)
s3d.join(part, boss)
slot_tool = s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), SLOT_DEPTH + 1.0)
slot_frames = s3d.ring(4, OUTER_DIAMETER / 2.0 - SLOT_DEPTH - CLEARANCE)
slot_tool = s3d.at(slot_tool, z=THICKNESS - SLOT_DEPTH - 1.0)
s3d.cut(part, s3d.at(slot_tool, on=slot_frames))
s3d.delete(slot_tool)
s3d.chamfer(part, CHAMFER_DISTANCE, angle=30.0)