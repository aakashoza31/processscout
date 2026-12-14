import sand3d as s3d
PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 5.0
BOSS_WIDTH = 30.0
BOSS_HEIGHT = 20.0
FILLET_RADIUS = 4.0
CHAMFER_SIZE = 0.5
SLOT_LENGTH = 30.0
SLOT_WIDTH = 12.0
HOLE_DIAMETER = 6.0
HOLE_PITCH = 20.0

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH), PLATE_THICKNESS)
boss = s3d.at(s3d.extrude("boss", s3d.rect(BOSS_WIDTH, BOSS_HEIGHT), PLATE_THICKNESS), y=PLATE_DEPTH / 2 + BOSS_HEIGHT / 2)
s3d.join(plate, boss)
s3d.fillet(plate, FILLET_RADIUS, edges="side")
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(3, 3, HOLE_PITCH, HOLE_PITCH))
slot = s3d.at(s3d.extrude("slot", s3d.slot(SLOT_LENGTH - SLOT_WIDTH / 4, SLOT_WIDTH / 2), PLATE_THICKNESS + 2 * CHAMFER_SIZE), z=-CHAMFER_SIZE)
s3d.cut(plate, slot)
s3d.chamfer(plate, CHAMFER_SIZE, edges="top")