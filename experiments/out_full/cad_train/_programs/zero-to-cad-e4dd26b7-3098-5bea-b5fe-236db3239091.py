import sand3d as s3d
import math

OUTER_DIAMETER = 100.0
PLATE_THICKNESS = 8.0
FILLET_RADIUS = 2.0
HOLE_DIAMETER = 5.0
COUNTERSINK_ANGLE = 82.0
COUNTERSINK_DEPTH = 2.5
HOLE_CIRCLE_RADIUS = 35.0
CENTRAL_BOSS_DIAMETER = 20.0
CENTRAL_BOSS_HEIGHT = 4.0
FRAME_WIDTH = 20.0
FRAME_HEIGHT = 8.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 6.0
RIB_SPACING = 20.0
CHAMFER_DISTANCE = 0.5

plate = s3d.cylinder("base plate", OUTER_DIAMETER, PLATE_THICKNESS)
s3d.fillet(plate, FILLET_RADIUS, edges="top")
boss = s3d.at(s3d.cylinder("central boss", CENTRAL_BOSS_DIAMETER, CENTRAL_BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
frame_side = OUTER_DIAMETER - 2 * FRAME_WIDTH
frame = s3d.at(s3d.box("frame", frame_side, frame_side, FRAME_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, frame)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, PLATE_THICKNESS, RIB_THICKNESS), z=PLATE_THICKNESS)
ribs = s3d.at(rib, on=s3d.ring(4, RIB_SPACING))
s3d.join(plate, ribs)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(12, HOLE_CIRCLE_RADIUS))
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="side", angle=45)
