import sand3d as s3d
import math

TUBE_LENGTH = 40.0
OUTER_DIA = 30.0
WALL_THK = 3.0
INNER_DIA = OUTER_DIA - 2 * WALL_THK
FLANGE_THK = 5.0
FLANGE_OUTER_DIA = 50.0
VENT_DIA = 10.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 8.0
RIB_LENGTH = 20.0
RIB_COUNT = 3
CHAMFER_DIST = 1.0
OVERLAP = 0.2
VENT_CUTTER_DEPTH = FLANGE_THK + 0.1

tube = s3d.tube("Tube", OUTER_DIA, INNER_DIA, TUBE_LENGTH)
flange = s3d.at(s3d.cylinder("Flange", FLANGE_OUTER_DIA, FLANGE_THK), z=TUBE_LENGTH)
s3d.join(tube, flange)
s3d.hole(tube, VENT_DIA, depth=VENT_CUTTER_DEPTH, on=s3d.Frame((0, 0, TUBE_LENGTH + FLANGE_THK)))
ribs = s3d.at(s3d.box("Rib", RIB_HEIGHT, RIB_WIDTH, RIB_LENGTH), z=(TUBE_LENGTH - RIB_LENGTH) / 2, on=s3d.ring(RIB_COUNT, OUTER_DIA / 2 + RIB_HEIGHT / 2 - OVERLAP))
s3d.join(tube, ribs)
s3d.chamfer(tube, CHAMFER_DIST, angle=30)
