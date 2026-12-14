import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 5.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 12.0
RIB_HEIGHT = 8.0
RIB_THICKNESS = 4.0
RIB_SPACING = 10.0
HOLE_DIAMETER = 8.0
HOLE_SPACING_X = 40.0
HOLE_SPACING_Y = 30.0
HOLE_GRID_COLS = 3
HOLE_GRID_ROWS = 2
CHAMFER_SIZE = 0.8

base = s3d.box("base", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
rib_vertical_length = PLATE_WIDTH - 2 * RIB_SPACING
rib_horizontal_length = PLATE_LENGTH - 2 * RIB_SPACING
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, rib_vertical_length, RIB_HEIGHT), x=-PLATE_LENGTH / 2 + RIB_SPACING, z=PLATE_THICKNESS)
ribs_right = s3d.at(s3d.copy(ribs), x=PLATE_LENGTH / 2 - RIB_SPACING)
ribs_front = s3d.at(s3d.box("rib", rib_horizontal_length, RIB_THICKNESS, RIB_HEIGHT), y=-PLATE_WIDTH / 2 + RIB_SPACING, z=PLATE_THICKNESS)
ribs_back = s3d.at(s3d.copy(ribs_front), y=PLATE_WIDTH / 2 - RIB_SPACING)
s3d.join(base, ribs, ribs_right, ribs_front, ribs_back)

boss_lower_height = BOSS_HEIGHT - CHAMFER_SIZE
boss = s3d.cylinder("boss", BOSS_DIAMETER, boss_lower_height)
boss_top = s3d.at(s3d.cylinder("boss top", BOSS_DIAMETER, CHAMFER_SIZE), z=boss_lower_height)
s3d.chamfer(boss_top, CHAMFER_SIZE, edges="top")
s3d.join(boss, boss_top)
s3d.join(base, boss)
