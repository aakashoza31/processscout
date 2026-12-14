import sand3d as s3d
import math
BODY_OUTER_DIAMETER = 80.0
BODY_LENGTH = 100.0
PASSAGE_DIAMETER = 30.0
RIB_THICKNESS = 5.0
RIB_LENGTH = 60.0
FILLET_RADIUS = 3.0
CHAMFER_DISTANCE = 2.0
FLANGE_DIAMETER = 100.0
FLANGE_THICKNESS = 5.0
MOUNT_HOLE_DIAMETER = 8.0
MOUNT_HOLE_SPACING = 60.0

body = s3d.extrude("body", s3d.circle(BODY_OUTER_DIAMETER), BODY_LENGTH)
s3d.hole(body, PASSAGE_DIAMETER)
rib = s3d.extrude("rib", s3d.circle(BODY_OUTER_DIAMETER + 2 * RIB_THICKNESS), RIB_LENGTH)
s3d.hole(rib, BODY_OUTER_DIAMETER)
rib = s3d.at(rib, z=(BODY_LENGTH - RIB_LENGTH) / 2)
s3d.join(body, rib)
flange = s3d.at(s3d.extrude("flange", s3d.circle(FLANGE_DIAMETER), FLANGE_THICKNESS), z=BODY_LENGTH)
s3d.join(body, flange)
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING).move(z=BODY_LENGTH + FLANGE_THICKNESS).move(y=0))
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top bottom")
s3d.fillet(body, FILLET_RADIUS, edges=["rib.top", "rib.bottom", "hole.rim"])