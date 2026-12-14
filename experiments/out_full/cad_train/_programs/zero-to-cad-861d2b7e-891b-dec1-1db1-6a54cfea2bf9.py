import sand3d as s3d
import math

OUTER_RADIUS = 30.0
WALL_THICKNESS = 1.0
CHANNEL_LENGTH = 80.0
FILLET_RADIUS = 0.7
HOLE_DIAMETER = 4.0
HOLE_PATTERN_RADIUS = (OUTER_RADIUS - WALL_THICKNESS) * 0.6
HOLE_COUNT = 6
POCKET_WIDTH = 20.0
POCKET_HEIGHT = 10.0
POCKET_DEPTH = 5.0
CUTTER_EXTRA_DEPTH = WALL_THICKNESS * 2
SEGMENTS = 64

INNER_RADIUS = (OUTER_RADIUS * math.cos(math.pi / 6) - WALL_THICKNESS) / math.cos(math.pi / 6)
body = s3d.at(s3d.extrude("HexagonalShell", s3d.polygon(6, OUTER_RADIUS * 2), CHANNEL_LENGTH), rz=30)
cavity = s3d.at(s3d.extrude("InteriorCavity", s3d.polygon(6, INNER_RADIUS * 2), CHANNEL_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS, rz=30)
s3d.cut(body, cavity)
s3d.pocket(body, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=body.face("top"))
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, HOLE_PATTERN_RADIUS))
s3d.fillet(body, FILLET_RADIUS, edges="side")