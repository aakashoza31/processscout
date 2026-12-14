import sand3d as s3d

FLANGE_DIAMETER = 70.0
FLANGE_THICKNESS = 8.0
SPACER_HEIGHT = 30.0
LOWER_DIAMETER = 45.0
CENTRAL_HOLE_DIAMETER = 12.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_RADIUS = 25.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
RIB_THICKNESS = 3.0
RIB_WIDTH = 12.0

base = s3d.cylinder("Spacer", LOWER_DIAMETER, SPACER_HEIGHT)
flange = s3d.extrude("Flange", s3d.polygon(6, FLANGE_DIAMETER), FLANGE_THICKNESS, on=s3d.Frame((0, 0, SPACER_HEIGHT)))
s3d.chamfer(flange, CHAMFER_DISTANCE, edges="top")
s3d.chamfer(flange, FILLET_RADIUS, edges="side")
s3d.join(base, flange)

rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_THICKNESS), SPACER_HEIGHT)
rib_x = s3d.copy(rib)
rib_y = s3d.at(s3d.copy(rib), rz=90)
s3d.join(base, rib_x, rib_y)
s3d.delete(rib)

s3d.hole(base, CENTRAL_HOLE_DIAMETER)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.ring(6, MOUNT_HOLE_RADIUS))