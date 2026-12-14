import sand3d as s3d

PLATE_DIAMETER = 40.0
PLATE_THICKNESS = 6.0
ARM_LENGTH = 45.0
ARM_WIDTH = 12.0
ARM_THICKNESS = PLATE_THICKNESS
FILLET_RADIUS = 1.5
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 4.0
CENTRAL_CHAMFER = 1.0
RIB_RADIUS = 8.0
RIB_HEIGHT = 1.5

plate = s3d.cylinder("plate", PLATE_DIAMETER, PLATE_THICKNESS)
rib = s3d.revolve("rib", [(0, -RIB_HEIGHT), (RIB_RADIUS - CENTRAL_CHAMFER, -RIB_HEIGHT), (RIB_RADIUS, -RIB_HEIGHT + CENTRAL_CHAMFER), (RIB_RADIUS, 0), (0, 0)])
part = s3d.join(plate, rib)
arm = s3d.extrude("arm", s3d.rect(ARM_WIDTH, ARM_THICKNESS, r=FILLET_RADIUS), ARM_LENGTH)
arms = s3d.at(arm, on=s3d.ring(4, PLATE_DIAMETER / 2))
part = s3d.join(part, arms)
part = s3d.at(part, z=RIB_HEIGHT)