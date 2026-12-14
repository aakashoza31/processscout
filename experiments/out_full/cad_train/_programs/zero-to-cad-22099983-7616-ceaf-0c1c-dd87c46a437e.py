import sand3d as s3d

PLATE_LENGTH = 90.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
EDGE_FILLET_RADIUS = 2.0
CENTRAL_HOLE_DIAMETER = 10.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING = 20.0

plate = s3d.box("Perforated plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.fillet(plate, EDGE_FILLET_RADIUS, edges="side")
s3d.pocket(plate, s3d.circle(CENTRAL_HOLE_DIAMETER), depth=PLATE_THICKNESS / 2, on=plate.face("bottom"))
side_bore = s3d.Frame((-PLATE_LENGTH / 2, -MOUNT_HOLE_SPACING / 4, PLATE_THICKNESS / 2), normal=(1, 0, 0), up=(0, 0, 1))
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=side_bore)