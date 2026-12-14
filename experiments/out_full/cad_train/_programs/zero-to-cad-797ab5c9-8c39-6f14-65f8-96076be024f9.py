import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_LENGTH = 50.0
PLATE_THICKNESS = 6.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 30.0
SLOT_SPACING = 20.0
BOSS_DIAMETER = 15.0
BOSS_HEIGHT = 4.0
FILLET_RADIUS = 1.5
CHAMFER_DISTANCE = 0.8
MOUNTING_HOLE_DIAMETER = 3.0
MOUNTING_HOLE_OFFSET = 25.0

plate = s3d.box("plate", PLATE_WIDTH, PLATE_LENGTH, PLATE_THICKNESS)
s3d.fillet(plate, FILLET_RADIUS, edges="all")
slot_tool = s3d.extrude("slot", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + 0.2)
slot_tool = s3d.at(slot_tool, rz=90)
s3d.cut(plate, s3d.at(s3d.copy(slot_tool), x=-SLOT_SPACING / 2), s3d.at(slot_tool, x=SLOT_SPACING / 2))
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.fillet(boss, FILLET_RADIUS, edges="all")
s3d.join(plate, boss)
s3d.hole(plate, MOUNTING_HOLE_DIAMETER, on=[(-MOUNTING_HOLE_OFFSET, 0), (MOUNTING_HOLE_OFFSET, 0)])