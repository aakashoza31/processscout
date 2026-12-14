import sand3d as s3d
PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 5.0
EDGE_CHAMFER = 0.8
BOSS_STRIP_WIDTH = 20.0
BOSS_HEIGHT = 4.0
BOSS_CIRCULAR_RADIUS = 8.0
HOLE_RADIUS = 3.0
HOLE_PATTERN_RADIUS = 15.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 30.0
SLOT_CHAMFER = 0.4

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS)
s3d.chamfer(plate, EDGE_CHAMFER, edges="side", angle=30)
strip = s3d.at(s3d.box("Boss strip", BOSS_STRIP_WIDTH, PLATE_DEPTH, BOSS_HEIGHT), z=PLATE_THICKNESS)
boss_y = PLATE_DEPTH / 2 - BOSS_STRIP_WIDTH / 2
boss = s3d.at(s3d.cylinder("Circular boss", BOSS_CIRCULAR_RADIUS * 2, BOSS_HEIGHT), y=boss_y, z=PLATE_THICKNESS)
s3d.join(plate, strip, boss)
s3d.hole(plate, HOLE_RADIUS, on=s3d.ring(4, HOLE_PATTERN_RADIUS))
slot = s3d.extrude("Slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + BOSS_HEIGHT + 2)
s3d.at(slot, z=-1)
s3d.cut(plate, slot)
