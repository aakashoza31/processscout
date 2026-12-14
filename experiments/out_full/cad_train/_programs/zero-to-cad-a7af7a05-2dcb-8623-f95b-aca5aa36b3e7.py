import sand3d as s3d

LEVER_LENGTH = 80.0
LEVER_WIDTH = 30.0
LEVER_THICKNESS = 10.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 4.0
RIB_SPACING = 8.0
RELIEF_RADIUS = 6.0
RELIEF_DEPTH = 8.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET = 10.0
CHAMFER_DISTANCE = 1.0

plate = s3d.extrude("Lever", s3d.rect(LEVER_LENGTH, LEVER_WIDTH), LEVER_THICKNESS)
plate = s3d.at(plate, x=5.5)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top")
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="bottom")
s3d.pocket(plate, s3d.circle(2 * RELIEF_RADIUS), depth=RELIEF_DEPTH, on=plate.face("top"))
s3d.hole(plate, HOLE_DIAMETER, on=[(-LEVER_LENGTH / 2 + HOLE_OFFSET + 5.5, 0), (LEVER_LENGTH / 2 - HOLE_OFFSET + 5.5, 0)])
rib = s3d.extrude("rib", s3d.rect(78.0, RIB_WIDTH), RIB_HEIGHT)
rib = s3d.at(rib, x=-6.5, z=LEVER_THICKNESS)
s3d.join(plate, rib)
s3d.fillet(plate, CHAMFER_DISTANCE / 2, edges="top")
