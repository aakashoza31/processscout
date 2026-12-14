import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 5.0
CORNER_RADIUS = 4.0
EDGE_CHAMFER = 0.8
POCKET_WIDTH = 30.0
POCKET_HEIGHT = 20.0
POCKET_DEPTH = 2.0
BOSS_RADIUS = 5.0
BOSS_HEIGHT = 4.0
BOSS_OFFSET_X = 20.0
BOSS_OFFSET_Y = -15.0
NONAGON_RADIUS = 5.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 20.0
GRID_ROWS = 2
GRID_COLS = 3

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=CORNER_RADIUS), PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=plate.face("top"))
hole_frames = s3d.grid(GRID_COLS, GRID_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y).move(x=-HOLE_SPACING_X / 2, y=-HOLE_SPACING_Y / 2)
hole_tool = s3d.extrude("Nonagon cutter", s3d.polygon(9, NONAGON_RADIUS * 2), PLATE_THICKNESS + 2)
s3d.cut(plate, s3d.at(hole_tool, on=hole_frames, z=-1))
foot = s3d.extrude("Boss foot", s3d.circle((BOSS_RADIUS - EDGE_CHAMFER) * 2), EDGE_CHAMFER, taper=-45)
shaft = s3d.at(s3d.cylinder("Boss shaft", BOSS_RADIUS * 2, BOSS_HEIGHT - EDGE_CHAMFER), x=BOSS_OFFSET_X, y=BOSS_OFFSET_Y, z=PLATE_THICKNESS + EDGE_CHAMFER)
foot = s3d.at(foot, x=BOSS_OFFSET_X, y=BOSS_OFFSET_Y, z=PLATE_THICKNESS)
s3d.join(plate, foot, shaft)