import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 6.0
EDGE_FILLET = 1.5
FRAME_HEIGHT = 12.0
FRAME_OUTER_DIA = 60.0
FRAME_WALL_THICKNESS = 3.0
FRAME_INNER_DIA = FRAME_OUTER_DIA - 2 * FRAME_WALL_THICKNESS
BOSS_RADIUS = 8.0
BOSS_HEIGHT = 10.0
HOLE_DIAMETER = 4.0
HOLE_COUNT = 10
HOLE_CIRCLE_RADIUS = 30.0
CHAMFER_DISTANCE = 0.5
OVERALL_HEIGHT = BASE_THICKNESS + FRAME_HEIGHT + BOSS_HEIGHT

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=EDGE_FILLET), BASE_THICKNESS)
frame_outer = s3d.at(s3d.extrude("frame_outer", s3d.polygon(5, FRAME_OUTER_DIA), FRAME_HEIGHT), z=BASE_THICKNESS, rz=18.0)
frame_inner = s3d.at(s3d.extrude("frame_inner", s3d.polygon(5, FRAME_INNER_DIA), FRAME_HEIGHT), z=BASE_THICKNESS, rz=18.0)
frame = s3d.cut(frame_outer, frame_inner)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, frame, boss)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_CIRCLE_RADIUS), depth=OVERALL_HEIGHT)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="all")