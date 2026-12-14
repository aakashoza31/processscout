import sand3d as s3d
import math

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
EDGE_HEIGHT = 8.0
EDGE_THICKNESS = 4.0
HOLE_DIAMETER = 5.5
HOLE_OFFSET_X = 12.0
HOLE_OFFSET_Y = 12.0
RIB_WIDTH = 5.0
RIB_SPACING = 15.0
RIB_HEIGHT = PLATE_THICKNESS / 2.0
CHAMFER_ANGLE_DEG = 20.0
CHAMFER_DIST = EDGE_HEIGHT * math.tan(math.radians(CHAMFER_ANGLE_DEG))

plate = s3d.box("ParametricPlate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
ribs = s3d.at(s3d.box("rib", PLATE_LENGTH - 2 * EDGE_THICKNESS, RIB_WIDTH, RIB_HEIGHT), on=[s3d.Frame((0, -RIB_SPACING / 2, 0)), s3d.Frame((0, RIB_SPACING / 2, 0))])
s3d.join(plate, ribs)
rim = s3d.box("rim", PLATE_LENGTH, PLATE_WIDTH, EDGE_HEIGHT)
opening = s3d.box("opening", PLATE_LENGTH - 2 * EDGE_THICKNESS, PLATE_WIDTH - 2 * EDGE_THICKNESS, EDGE_HEIGHT + PLATE_THICKNESS + EDGE_HEIGHT + 2 * CHAMFER_DIST)
opening = s3d.at(opening, z=-(PLATE_THICKNESS + 2 * CHAMFER_DIST) / 2)
s3d.cut(rim, opening)
rim = s3d.at(rim, z=PLATE_THICKNESS)
s3d.join(plate, rim)
s3d.hole(plate, HOLE_DIAMETER, on=[(HOLE_OFFSET_X, HOLE_OFFSET_Y)])
s3d.chamfer(plate, CHAMFER_DIST, edges="top", angle=CHAMFER_ANGLE_DEG)
