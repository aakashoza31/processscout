import sand3d as s3d

PLATE_WIDTH = 60.0
PLATE_DEPTH = 30.0
PLATE_THICKNESS = 5.0
BOSS_RADIUS = 8.0
BOSS_HEIGHT = 6.0
SET_SCREW_COUNT = 4
SET_SCREW_RADIUS = 15.0
SET_SCREW_DIAMETER = 2.5
SET_SCREW_CBORE_DIAMETER = 5.0
SET_SCREW_CBORE_DEPTH = 3.0
CHAMFER_SIZE = 1.0
SLOT_WIDTH = 2.0
SLOT_LENGTH = 10.0
SLOT_OFFSET = 12.0

plate = s3d.extrude("Part", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.hole(plate, SET_SCREW_DIAMETER, on=s3d.ring(SET_SCREW_COUNT, SET_SCREW_RADIUS), cbore=(SET_SCREW_CBORE_DIAMETER, SET_SCREW_CBORE_DEPTH))
slot_tool = s3d.box("slot cutter", PLATE_THICKNESS, SLOT_WIDTH, SLOT_LENGTH)
slot_tool = s3d.at(slot_tool, x=PLATE_WIDTH / 2 - PLATE_THICKNESS / 2, y=SLOT_OFFSET, z=PLATE_THICKNESS / 2 - SLOT_LENGTH / 2)
slot_other = s3d.transform(s3d.copy(slot_tool), mirror="x")
s3d.cut(plate, slot_tool, slot_other)