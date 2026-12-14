import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 70.0
PLATE_THICKNESS = 6.0
SLOT_WIDTH = 15.0
SLOT_LENGTH = 80.0
SLOT_ANGLE_DEG = 45.0
HOLE_DIAMETER = 8.0
COUNTERSINK_DIAMETER = 12.0
COUNTERSINK_DEPTH = 4.0
HOLE_SPACING = 40.0
EDGE_CHAMFER = 2.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 3.0
RIB_SPACING = 20.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 4.0

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
slot_tool = s3d.at(s3d.extrude("Slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), PLATE_THICKNESS + 2.0), z=-1.0, rz=SLOT_ANGLE_DEG)
plate = s3d.cut(plate, slot_tool)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(3, 1, HOLE_SPACING), csk=(COUNTERSINK_DIAMETER, 90))
s3d.chamfer(plate, EDGE_CHAMFER, edges="side")
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, PLATE_WIDTH - 2 * EDGE_CHAMFER, RIB_HEIGHT), on=s3d.grid(5, 1, RIB_SPACING))
s3d.join(plate, ribs)
boss = s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.join(plate, boss)