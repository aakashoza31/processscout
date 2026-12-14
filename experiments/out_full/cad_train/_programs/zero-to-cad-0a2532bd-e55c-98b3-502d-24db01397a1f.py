import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
FLANGE_THICKNESS = 5.0
WALL_THICKNESS = 1.0
GROOVE_WIDTH = 4.0
GROOVE_DEPTH = 1.0
CENTRAL_HOLE_DIAMETER = 12.0
FILLET_RADIUS = 0.5
RIB_WIDTH = 6.0
RIB_HEIGHT = 3.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_COUNT = 6
MOUNT_HOLE_RADIUS = 30.0

flange = s3d.cylinder("flange", OUTER_DIAMETER, FLANGE_THICKNESS)
s3d.hole(flange, CENTRAL_HOLE_DIAMETER)
groove = s3d.tube("groove", OUTER_DIAMETER - WALL_THICKNESS + GROOVE_WIDTH, OUTER_DIAMETER - WALL_THICKNESS - GROOVE_WIDTH, GROOVE_DEPTH + WALL_THICKNESS)
groove = s3d.at(groove, z=FLANGE_THICKNESS - GROOVE_DEPTH)
s3d.cut(flange, groove)
s3d.hole(flange, MOUNT_HOLE_DIAMETER, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_RADIUS))

def rib_at(frame):
    rib = s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT)
    rib = s3d.at(rib, z=FLANGE_THICKNESS, on=frame)
    return s3d.chamfer(rib, FILLET_RADIUS, angle=45)

ribs = [rib_at(frame) for frame in s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_RADIUS)]
s3d.join(flange, ribs)
