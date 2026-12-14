import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 60.0
BASE_HEIGHT = 12.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 20.0
POCKET_HEIGHT = 6.0
FILLET_RADIUS = 2.5
CHAMFER_DISTANCE = 1.0
HOLE_DIAMETER = 3.2
HOLE_PATTERN_RADIUS = 20.0
HOLE_COUNT = 5

part = s3d.box("part", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
s3d.fillet(part, FILLET_RADIUS, edges="top")
s3d.chamfer(part, CHAMFER_DISTANCE, edges="bottom")
s3d.pocket(part, s3d.rect(POCKET_WIDTH, POCKET_DEPTH), depth=POCKET_HEIGHT, on=part.face("top"))
s3d.hole(part, HOLE_DIAMETER, on=[(0, 0), *s3d.ring(4, HOLE_PATTERN_RADIUS)])