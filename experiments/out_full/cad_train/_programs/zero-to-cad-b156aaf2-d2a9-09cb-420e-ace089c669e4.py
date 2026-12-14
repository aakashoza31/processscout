import sand3d as s3d
import math

FLANGE_OUTER_DIAMETER = 80.0
FLANGE_THICKNESS = 10.0
CUTOUT_RADIUS = 20.0
HOLE_RADIUS = 3.0
HOLE_OFFSET_RADIUS = 30.0
COUNTERSINK_ANGLE = 82.0
COUNTERSINK_DEPTH = 2.0
CHAMFER_DISTANCE = 0.5
RIB_WIDTH = 5.0
RIB_HEIGHT = 3.0
RIB_LENGTH = 30.0
RIB_SPACING = 12.0

flange = s3d.cylinder("Flange", FLANGE_OUTER_DIAMETER, FLANGE_THICKNESS)
s3d.hole(flange, CUTOUT_RADIUS * 2)
s3d.hole(flange, HOLE_RADIUS * 2, on=s3d.ring(4, HOLE_OFFSET_RADIUS))
rib_offset = (CUTOUT_RADIUS + RIB_SPACING) / math.sqrt(2)
rib_frames = [s3d.Frame((rib_offset, rib_offset, 0)), s3d.Frame((-rib_offset, rib_offset, 0)), s3d.Frame((-rib_offset, -rib_offset, 0)), s3d.Frame((rib_offset, -rib_offset, 0))]
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), on=rib_frames)
s3d.join(flange, ribs)
s3d.chamfer(flange, CHAMFER_DISTANCE, angle=45)
