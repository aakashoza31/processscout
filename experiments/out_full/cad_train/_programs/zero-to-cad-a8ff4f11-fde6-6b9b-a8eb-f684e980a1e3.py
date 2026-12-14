import sand3d as s3d
import math

PLATE_DIAMETER = 80.0
PLATE_THICKNESS = 4.0
FLANGE_WIDTH = 6.0
FLANGE_HEIGHT = 2.0
CHAMFER_DISTANCE = 1.0
VENT_COUNT = 12
VENT_RADIUS = 25.0
VENT_FLAT_TO_FLAT = 8.0
SCREW_HOLE_DIA = 3.0
RIB_THICKNESS = 1.0
RIB_WIDTH = 4.0

FLANGE_INNER_DIAMETER = PLATE_DIAMETER - 2 * FLANGE_WIDTH
RIB_LENGTH = PLATE_DIAMETER - 2 * FLANGE_WIDTH
VENT_DIAMETER = 2 * VENT_FLAT_TO_FLAT / math.sqrt(3)

plate = s3d.cylinder("plate", PLATE_DIAMETER, PLATE_THICKNESS)
vent_tool = s3d.extrude("hexagonal_vent", s3d.polygon(6, VENT_DIAMETER), PLATE_THICKNESS + 2)
vent_tools = s3d.at(vent_tool, z=-1, on=s3d.ring(VENT_COUNT, VENT_RADIUS))
s3d.cut(plate, vent_tools)
flange = s3d.tube("flange", PLATE_DIAMETER, FLANGE_INNER_DIAMETER, FLANGE_HEIGHT)
flange = s3d.at(flange, z=PLATE_THICKNESS)
s3d.join(plate, flange)
s3d.hole(plate, SCREW_HOLE_DIA, on=s3d.ring(4, FLANGE_INNER_DIAMETER / 2 - 5))
rib = s3d.box("underside_rib", RIB_WIDTH, RIB_LENGTH, RIB_THICKNESS)
rib = s3d.at(rib, z=-RIB_THICKNESS)
s3d.join(plate, rib)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top")