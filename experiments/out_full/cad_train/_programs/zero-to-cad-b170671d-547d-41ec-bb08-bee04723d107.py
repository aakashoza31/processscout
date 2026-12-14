import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 8.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 10.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 30.0
FILLET_RADIUS = 3.0
CHAMFER_DISTANCE = 1.0
SLOT_WIDTH = 10.0
SLOT_DEPTH = 20.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS)
s3d.fillet(plate, FILLET_RADIUS, edges="top")
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="bottom")
slot = s3d.at(s3d.box("slot", SLOT_DEPTH, SLOT_WIDTH, PLATE_THICKNESS * 3), x=PLATE_WIDTH / 2 - SLOT_DEPTH / 2, z=-PLATE_THICKNESS)
s3d.cut(plate, slot)
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(3, 1, HOLE_SPACING))