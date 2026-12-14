import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 5.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 8.0
HOLE_RADIUS = 4.0
HOLE_PITCH_X = 20.0
HOLE_PITCH_Y = 20.0
HOLE_COUNT_X = 3
HOLE_COUNT_Y = 2
SLOT_WIDTH = HOLE_RADIUS * 2.0
SLOT_LENGTH = HOLE_PITCH_X * 0.9
CHAMFER_SIZE = 0.7
RIB_THICKNESS = 3.0
RIB_HEIGHT = PLATE_THICKNESS
RIB_WIDTH = 8.0
RIB_OFFSET_Y = 10.0

plate = s3d.box("plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS)
rib = s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS)
ribs = s3d.at(rib, on=s3d.grid(2, 1, PLATE_WIDTH - RIB_WIDTH).move(y=RIB_OFFSET_Y), z=RIB_THICKNESS / 2)
s3d.join(plate, ribs)
s3d.hole(plate, HOLE_RADIUS * 2, on=s3d.grid(HOLE_COUNT_X, HOLE_COUNT_Y, HOLE_PITCH_X, HOLE_PITCH_Y))
slot_tool = s3d.extrude("slot tool", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + BOSS_HEIGHT + RIB_THICKNESS + CHAMFER_SIZE, both=True)
slots = s3d.at(slot_tool, on=s3d.grid(HOLE_COUNT_X - 1, 1, HOLE_PITCH_X))
s3d.cut(plate, slots)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.chamfer(plate, CHAMFER_SIZE, edges="side", angle=1.0)
