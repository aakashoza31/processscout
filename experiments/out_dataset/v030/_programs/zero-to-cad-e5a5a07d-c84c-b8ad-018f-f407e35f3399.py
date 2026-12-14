import sand3d as s3d
PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 5.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 8.0
SLOT_LENGTH = 50.0
SLOT_WIDTH = 6.0
SLOT_SPACING = 20.0
HOLE_DIAMETER = 4.0
HOLE_PITCH_X = 30.0
HOLE_PITCH_Y = 20.0
CHAMFER_SIZE = 0.8

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH), PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE, edges="bottom")
boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.join(plate, boss)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(3, 2, HOLE_PITCH_X, HOLE_PITCH_Y))
slots = s3d.extrude("slot cutters", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + BOSS_HEIGHT)
slots = s3d.at(slots, on=s3d.grid(1, 2, 0, SLOT_SPACING), z=0)
s3d.cut(plate, slots)