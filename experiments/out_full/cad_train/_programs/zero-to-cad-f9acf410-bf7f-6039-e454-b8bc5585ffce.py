import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 8.0
CAVITY_LENGTH = 30.0
CAVITY_WIDTH = 20.0
CAVITY_DEPTH = 5.0
CAVITY_CIRCLE_DIA = 10.0
HOLE_DIAMETER = 6.0
HOLE_DEPTH = 6.0
HOLE_SPACING = 20.0
MOUNT_CHAMFER = 1.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 5.0
RIB_SPACING = 15.0
plate = s3d.at(s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS), z=PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(CAVITY_LENGTH, CAVITY_WIDTH), depth=CAVITY_DEPTH, on=plate.face("top"))
s3d.hole(plate, CAVITY_CIRCLE_DIA, depth=CAVITY_DEPTH, on=plate.face("top"))
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(3, 1, HOLE_SPACING).move(z=2 * PLATE_THICKNESS))
ribs = s3d.at(s3d.box("Ribs", RIB_WIDTH, RIB_HEIGHT, PLATE_THICKNESS), on=s3d.grid(3, 1, RIB_SPACING))
s3d.join(plate, ribs)
s3d.chamfer(plate, MOUNT_CHAMFER, edges="side")