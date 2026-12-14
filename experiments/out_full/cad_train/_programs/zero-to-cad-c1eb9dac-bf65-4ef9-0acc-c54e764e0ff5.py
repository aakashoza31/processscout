import sand3d as s3d
import math

LEAF_LENGTH = 80.0
LEAF_WIDTH = 30.0
LEAF_THICKNESS = 6.0
TAPER_LENGTH = 20.0
CENTRAL_HOLE_DIAMETER = 8.0
COUNTERSINK_DIAMETER = 12.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 40.0
EDGE_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 8.0
RIB_SPACING = 12.0

leaf = s3d.extrude("Leaf", s3d.poly([(-LEAF_LENGTH/2, -LEAF_WIDTH/2), (LEAF_LENGTH/2-TAPER_LENGTH, -LEAF_WIDTH/2), (LEAF_LENGTH/2, 0), (LEAF_LENGTH/2-TAPER_LENGTH, LEAF_WIDTH/2), (-LEAF_LENGTH/2, LEAF_WIDTH/2)]), LEAF_THICKNESS)
s3d.chamfer(leaf, CHAMFER_DISTANCE, angle=30)
s3d.fillet(leaf, EDGE_RADIUS, edges="top")
s3d.hole(leaf, CENTRAL_HOLE_DIAMETER, on=(0, 0), csk=(COUNTERSINK_DIAMETER, 6.0))
s3d.hole(leaf, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))
s3d.pocket(leaf, s3d.rect(RIB_WIDTH, LEAF_THICKNESS*0.5), depth=RIB_HEIGHT, on=s3d.grid(4, 1, RIB_SPACING))
pegs = [s3d.at(s3d.cylinder("cutter remnant", CENTRAL_HOLE_DIAMETER+0.2, 18.0), x=0, y=0, z=-6.0)]
pegs.extend(s3d.at(s3d.cylinder("mount cutter remnant", MOUNT_HOLE_DIAMETER+0.2, 18.0), x=x, y=0, z=-6.0) for x in (-MOUNT_HOLE_SPACING/2, MOUNT_HOLE_SPACING/2))
s3d.join(leaf, pegs)