import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 60.0
BASE_THICK = 5.0
FRAME_OUTER_WIDTH = 78.0
FRAME_OUTER_DEPTH = 58.0
FRAME_WALL_THICK = 3.0
FRAME_HEIGHT = 6.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 10.0
CHAMFER_DIST = 0.5
BASE_CORNER_RADIUS = 2.0
FRAME_INNER_WIDTH = FRAME_OUTER_WIDTH - 2 * FRAME_WALL_THICK
FRAME_INNER_DEPTH = FRAME_OUTER_DEPTH - 2 * FRAME_WALL_THICK

base = s3d.extrude("Parametric tray", s3d.rect(BASE_WIDTH, BASE_DEPTH, r=BASE_CORNER_RADIUS), BASE_THICK)
frame = s3d.extrude("frame", s3d.rect(FRAME_OUTER_WIDTH, FRAME_OUTER_DEPTH), FRAME_HEIGHT)
s3d.at(frame, z=BASE_THICK)
s3d.join(base, frame)
pocket = s3d.at(s3d.extrude("pocket", s3d.rect(FRAME_INNER_WIDTH, FRAME_INNER_DEPTH), FRAME_HEIGHT), z=BASE_THICK)
s3d.cut(base, pocket)
boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.join(base, boss)
s3d.chamfer(base, CHAMFER_DIST, edges="top", angle=30)
