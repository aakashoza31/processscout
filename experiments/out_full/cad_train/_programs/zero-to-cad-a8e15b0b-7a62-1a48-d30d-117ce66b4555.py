import sand3d as s3d

PLATE_WIDTH = 80
PLATE_DEPTH = 60
PLATE_THICK = 5
PLATE_FILLET = 2
BOSS_RADIUS = 12
BOSS_HEIGHT = 6
SLOT_LENGTH = 40
SLOT_DIAMETER = 6
SLOT_SPACING = 20
HOLE_RADIUS = 3
HOLE_PITCH_X = 20
HOLE_PITCH_Y = 20
HOLE_COLS = 3
HOLE_ROWS = 2
CHAMFER_SIZE = 0.5

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, r=PLATE_FILLET), PLATE_THICK)
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_PITCH_X, HOLE_PITCH_Y))
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=PLATE_THICK)
s3d.join(plate, boss)
slot_tool = s3d.extrude("slot_tool", s3d.slot(SLOT_LENGTH, SLOT_DIAMETER), BOSS_HEIGHT)
slot_tool = s3d.at(slot_tool, z=PLATE_THICK)
s3d.cut(plate, s3d.at(s3d.copy(slot_tool), y=-SLOT_SPACING / 2), s3d.at(slot_tool, y=SLOT_SPACING / 2))