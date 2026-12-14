import sand3d as s3d

PLATE_WIDTH = 80
PLATE_DEPTH = 60
PLATE_THICKNESS = 5
BOSS_HEIGHT = 10
BOSS_RADIUS = 12
HOLE_PITCH = 15
HOLE_ROWS = 4
HOLE_COLS = 4
HOLE_DIAMETER = 8
SLOT_LENGTH = 12
SLOT_WIDTH = 4
CHAMFER_SIZE = 0.8
RIB_HEIGHT = 2
RIB_WIDTH = 4
RIB_SPACING = 20
RIB_COUNT = int(PLATE_WIDTH / RIB_SPACING) + 1
TOTAL_CUT_DEPTH = PLATE_THICKNESS + BOSS_HEIGHT + RIB_HEIGHT + 2

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
plate = s3d.at(plate, z=RIB_HEIGHT)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=PLATE_THICKNESS + RIB_HEIGHT)
s3d.join(plate, boss)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, PLATE_DEPTH, RIB_HEIGHT), z=0)
ribs = s3d.at(ribs, on=s3d.grid(RIB_COUNT, 1, RIB_SPACING))
s3d.join(plate, ribs)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_PITCH, HOLE_PITCH))
slots = s3d.extrude("Slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), TOTAL_CUT_DEPTH)
slots = s3d.at(slots, z=-1)
slots = s3d.at(slots, on=s3d.grid(HOLE_COLS-1, HOLE_ROWS, HOLE_PITCH, HOLE_PITCH))
s3d.cut(plate, slots)