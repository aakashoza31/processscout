import sand3d as s3d
import math
OUTER_DIAMETER = 80
INNER_DIAMETER = 30
HUB_HEIGHT = 12
FLANGE_THICKNESS = 12
GROOVE_ANGLE = 30
GROOVE_DEPTH = 6
PILOT_DIAMETER = 5
KEY_WIDTH = 4
KEY_LENGTH = 20
KEY_DEPTH = 3
SET_SCREW_DIAMETER = 3
SET_SCREW_OFFSET = 7.5
CHAMFER_LENGTH = 2
GROOVE_CHAMFER = 1
HOLE_DIAMETER = 2
HOLE_COUNT = 8
HOLE_OFFSET_RADIUS = 11
RELIEF_DEPTH = 0.5
RELIEF_WIDTH = 64
body = s3d.at(s3d.extrude("flange", s3d.circle(OUTER_DIAMETER), FLANGE_THICKNESS), z=HUB_HEIGHT)
hub = s3d.extrude("hub", s3d.circle(INNER_DIAMETER), HUB_HEIGHT)
s3d.join(body, hub)
s3d.hole(body, PILOT_DIAMETER)
s3d.hole(body, SET_SCREW_DIAMETER, on=(SET_SCREW_OFFSET, 0))
s3d.hole(body, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_OFFSET_RADIUS))
key = s3d.at(s3d.box("key recess", KEY_WIDTH, KEY_LENGTH, KEY_DEPTH), z=HUB_HEIGHT-KEY_DEPTH)
s3d.cut(body, key)
groove_width = 2 * GROOVE_DEPTH * math.tan(math.radians(GROOVE_ANGLE / 2))
groove = s3d.at(s3d.box("radial groove", GROOVE_DEPTH, groove_width, FLANGE_THICKNESS+2), x=OUTER_DIAMETER/2-GROOVE_DEPTH/2, z=HUB_HEIGHT)
s3d.cut(body, groove)
s3d.chamfer(body, GROOVE_CHAMFER, angle=45)
s3d.chamfer(body, CHAMFER_LENGTH, angle=45, edges="top")
relief = s3d.at(s3d.box("top relief", RELIEF_WIDTH, FLANGE_THICKNESS, RELIEF_DEPTH+2), z=HUB_HEIGHT+FLANGE_THICKNESS-RELIEF_DEPTH-2)
s3d.cut(body, relief)