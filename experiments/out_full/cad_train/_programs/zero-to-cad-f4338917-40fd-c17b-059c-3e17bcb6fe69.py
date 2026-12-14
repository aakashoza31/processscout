import sand3d as s3d

HEX_DIAMETER = 80
PLATE_THICKNESS = 8
MOUNT_HOLE_DIA = 6
MOUNT_HOLE_SPACING = 30
CENTRAL_HOLE_DIA = 12
CENTRAL_HOLE_DEPTH = 4
RECESS_RADIUS = 15
RECESS_DEPTH = 2
RIB_HEIGHT = 2
RIB_WIDTH = 5
RIB_LENGTH = 20
RIB_SPACING = 25
CHAMFER_DIST = 1.5

plate = s3d.extrude("BasePlate", s3d.polygon(6, HEX_DIAMETER), PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_DIST)
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING, MOUNT_HOLE_SPACING))
s3d.hole(plate, CENTRAL_HOLE_DIA, depth=CENTRAL_HOLE_DEPTH, on=plate.face("top"))
s3d.pocket(plate, s3d.circle(RECESS_RADIUS * 2), depth=RECESS_DEPTH, on=plate.face("top"))
rib = s3d.extrude("UndersideRib", s3d.rect(RIB_WIDTH, RIB_LENGTH), RIB_HEIGHT)
s3d.at(rib, z=-RIB_HEIGHT)
s3d.join(plate, rib)