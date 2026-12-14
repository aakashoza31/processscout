import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 50.0
PLATE_THICKNESS = 5.0
FILLET_RADIUS = 2.0
CHAMFER_SIZE = 0.5
SLOT_LENGTH = PLATE_DEPTH * 0.9
SLOT_HALF_HEIGHT = 2.0
SLOT_OFFSET_FROM_EDGE = 10.0
HOLE_RADIUS = 3.5
HOLE_PITCH_X = 20.0
STAGGER_OFFSET = 10.0
RIB_WIDTH = 30.0
RIB_LENGTH = 10.0
RIB_DEPTH = 2.0
BOSS_RADIUS = 5.0
BOSS_HEIGHT = 4.0

plate = s3d.at(s3d.box("plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS), z=4.0)
s3d.fillet(plate, FILLET_RADIUS, edges="top")
s3d.chamfer(plate, CHAMFER_SIZE, edges="bottom")
slot_center_x = -PLATE_WIDTH / 2 + SLOT_OFFSET_FROM_EDGE + SLOT_LENGTH / 2
slot_tool = s3d.at(s3d.extrude("slot", s3d.slot(SLOT_LENGTH, SLOT_HALF_HEIGHT), PLATE_THICKNESS + 2 * FILLET_RADIUS + 2.0), x=slot_center_x, z=2.0)
s3d.cut(plate, slot_tool)
holes = [(-25, -15), (-5, -15), (15, -15), (35, -5), (-5, -5), (15, -5), (35, 5)]
for x, y in holes:
    s3d.hole(plate, HOLE_RADIUS * 2, on=(x, y))
s3d.pocket(plate, s3d.rect(RIB_WIDTH, RIB_LENGTH), depth=RIB_DEPTH, on=plate.face("bottom").move(y=-PLATE_DEPTH / 4))
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), x=PLATE_WIDTH / 4, y=PLATE_DEPTH / 4)
s3d.join(plate, boss)