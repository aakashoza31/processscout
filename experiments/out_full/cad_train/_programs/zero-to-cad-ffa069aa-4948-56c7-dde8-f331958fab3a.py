import sand3d as s3d
import math

JAW_LENGTH = 80.0
JAW_THICKNESS = 12.0
RIB_WIDTH = 15.0
RIB_HEIGHT = 5.0
BOLT_HOLE_DIAMETER = 6.0
HOLE_RADIAL_OFFSET = JAW_THICKNESS / 2
FILLET_RADIUS = 0.5

rib_start = (JAW_LENGTH - RIB_WIDTH) / 2
rib_end = (JAW_LENGTH + RIB_WIDTH) / 2
jaw = s3d.revolve("jaw", [(0, 0), (JAW_LENGTH, 0), (JAW_LENGTH, JAW_THICKNESS), (rib_end, JAW_THICKNESS), (rib_end, JAW_THICKNESS + RIB_HEIGHT), (rib_start, JAW_THICKNESS + RIB_HEIGHT), (rib_start, JAW_THICKNESS), (0, JAW_THICKNESS)])
s3d.hole(jaw, BOLT_HOLE_DIAMETER, on=s3d.Frame((JAW_LENGTH / 2, 0, HOLE_RADIAL_OFFSET), normal=(1, 0, 0)))
s3d.chamfer(jaw, FILLET_RADIUS, angle=20)