import sand3d as s3d

OUTER_RADIUS = 45.0
INNER_HOLE_DIAMETER = 20.0
PLATE_THICKNESS = 8.0
POCKET_MARGIN = 10.0
POCKET_DEPTH = 4.0
POCKET_FILLET_RADIUS = 2.0
MOUNTING_HOLE_DIAMETER = 5.0
MOUNTING_HOLE_OFFSET = 5.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 6.0
RIB_LENGTH = 12.0
RIB_SPACING = 20.0
COUNTERBORE_DIAMETER = 9.0
COUNTERBORE_DEPTH = 2.0

pocket_width = INNER_HOLE_DIAMETER + 2 * POCKET_MARGIN
mount_radius = OUTER_RADIUS - MOUNTING_HOLE_OFFSET

plate = s3d.cylinder("Plate", 2 * OUTER_RADIUS, PLATE_THICKNESS)
plate = s3d.at(plate, z=0)
plate = s3d.pocket(plate, s3d.rect(pocket_width, pocket_width), depth=POCKET_DEPTH, on=plate.face("top"))
plate = s3d.fillet(plate, POCKET_FILLET_RADIUS, edges="top")
s3d.hole(plate, MOUNTING_HOLE_DIAMETER, on=s3d.ring(4, mount_radius))
rib = s3d.box("Underside rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT)
rib = s3d.at(rib, x=5, y=5, z=-RIB_HEIGHT)
s3d.join(plate, rib)
s3d.hole(plate, MOUNTING_HOLE_DIAMETER, on=s3d.Frame((mount_radius, 0, 0), normal=(0, 0, -1)), cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))