import sand3d as s3d

CENTER_SPACING = 43.48
OUTER_RADIUS = 11.43
MOUNT_HOLE_RADIUS = 6.72
PLATE_DEPTH = 106.68
CENTER_HOLE_RADIUS = 25.4
CENTER_HOLE_DEPTH = 25.4
FILLET_RADIUS = 5.08

plate = s3d.extrude("plate", s3d.slot(2 * (CENTER_SPACING + OUTER_RADIUS), 2 * OUTER_RADIUS), PLATE_DEPTH)
s3d.fillet(plate, FILLET_RADIUS, edges="top bottom")
s3d.hole(plate, 2 * CENTER_HOLE_RADIUS, depth=CENTER_HOLE_DEPTH, on=s3d.Frame((0, -OUTER_RADIUS, PLATE_DEPTH / 2), normal=(0, -1, 0), up=(0, 0, 1)))
s3d.fillet(plate, FILLET_RADIUS, edges="hole")
s3d.hole(plate, 2 * MOUNT_HOLE_RADIUS, on=s3d.ring(2, CENTER_SPACING))