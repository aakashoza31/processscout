import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 50.0
PLATE_THICKNESS = 4.0
EDGE_FILLET_RADIUS = 4.0
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 5.0
HOLE_PITCH_X = 20.0
HOLE_PITCH_Y = 20.0
HOLES_X = 3
HOLES_Y = 2
BOSS_WIDTH = 30.0
BOSS_DEPTH = 20.0
BOSS_HEIGHT = 6.0
SLOT_LENGTH_FACTOR = 0.8

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, r=EDGE_FILLET_RADIUS), PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLES_X, HOLES_Y, HOLE_PITCH_X, HOLE_PITCH_Y))
slot_length = HOLE_PITCH_X * SLOT_LENGTH_FACTOR
slots = s3d.extrude("slot cutters", s3d.slot(slot_length, HOLE_DIAMETER), PLATE_THICKNESS + BOSS_HEIGHT + 2.0, both=True)
s3d.cut(plate, s3d.at(slots, on=s3d.grid(HOLES_X - 1, 1, HOLE_PITCH_X)))
boss = s3d.extrude("boss", s3d.rect(BOSS_WIDTH, BOSS_DEPTH), BOSS_HEIGHT, taper=CHAMFER_SIZE * 45)
s3d.at(boss, z=PLATE_THICKNESS)
s3d.join(plate, boss)