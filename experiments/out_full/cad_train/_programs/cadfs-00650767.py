import sand3d as s3d

BASE_WIDTH = 100.0
BASE_DEPTH = 100.0
BASE_THICKNESS = 10.0
BOSS_RADIUS = 30.0
BOSS_HEIGHT = 10.0
EDGE_HOLE_X = 41.0
EDGE_HOLE_Z = 10.0
EDGE_HOLE_RADIUS = 4.65
BOLT_CIRCLE_RADIUS = 23.09
BOLT_X = 20.0
BOLT_Y = 11.55
BOLT_HOLE_RADIUS = 2.8
RECESS_RADIUS = 4.1
RECESS_DEPTH = 5.0

part = s3d.box("plate", BASE_WIDTH, BASE_DEPTH, BASE_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=BASE_THICKNESS)
s3d.join(part, boss)
s3d.hole(part, 2 * EDGE_HOLE_RADIUS, on=[s3d.Frame((-EDGE_HOLE_X, 0, EDGE_HOLE_Z), (0, 1, 0)), s3d.Frame((EDGE_HOLE_X, 0, EDGE_HOLE_Z), (0, 1, 0))])
bolt_frames = [s3d.Frame((0, BOLT_CIRCLE_RADIUS, 0)), s3d.Frame((BOLT_X, -BOLT_Y, 0)), s3d.Frame((-BOLT_X, -BOLT_Y, 0))]
s3d.hole(part, 2 * BOLT_HOLE_RADIUS, on=bolt_frames)
for frame in bolt_frames:
    s3d.pocket(part, s3d.polygon(6, 2 * RECESS_RADIUS), depth=RECESS_DEPTH, on=frame)
