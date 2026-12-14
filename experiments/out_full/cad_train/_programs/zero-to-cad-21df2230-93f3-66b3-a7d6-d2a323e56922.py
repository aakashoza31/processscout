import sand3d as s3d
import math

KNOB_HEIGHT = 50.0
OUTER_RADIUS = 30.0
WALL_THICKNESS = 1.0
RIB_HEIGHT = 15.0
RIB_THICKNESS = 2.0
FLANGE_HEIGHT = 5.0
FLANGE_EXTRA = 5.0
MOUNT_HOLE_DIAMETER = 6.0
EDGE_CHAMFER = 0.2

knob = s3d.cylinder("knob", 2 * OUTER_RADIUS, KNOB_HEIGHT)
rib = s3d.at(s3d.cylinder("internal rib", 2 * (OUTER_RADIUS - WALL_THICKNESS - RIB_THICKNESS), RIB_HEIGHT), z=KNOB_HEIGHT - RIB_HEIGHT)
s3d.join(knob, rib)
flange = s3d.cylinder("base flange", 2 * (OUTER_RADIUS + FLANGE_EXTRA), FLANGE_HEIGHT)
s3d.join(knob, flange)
cavity = s3d.at(s3d.cylinder("interior cavity", 2 * (OUTER_RADIUS - WALL_THICKNESS), KNOB_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(knob, cavity)
hole = s3d.at(s3d.cylinder("mounting hole", MOUNT_HOLE_DIAMETER, 2 * WALL_THICKNESS + EDGE_CHAMFER), z=KNOB_HEIGHT - WALL_THICKNESS)
s3d.cut(knob, hole)
s3d.chamfer(knob, EDGE_CHAMFER, edges="all", angle=30)