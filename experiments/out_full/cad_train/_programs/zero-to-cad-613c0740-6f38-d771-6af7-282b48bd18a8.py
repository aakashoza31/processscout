import sand3d as s3d

PLATE_WIDTH = 60.0
PLATE_DEPTH = 20.0
PLATE_THICKNESS = 6.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 15.0
RIB_SPACING = 10.0
RIB_OUTWARD = 6.0
HOLE_DIAMETER = 8.0
FILLET_RADIUS = 3.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 30.0
OVERLAP = 2.0

base = s3d.box("Bracket", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS)
ribs = s3d.box("Rib", RIB_THICKNESS, RIB_OUTWARD + OVERLAP, RIB_HEIGHT)
ribs = s3d.at(ribs, y=PLATE_DEPTH / 2 - OVERLAP + (RIB_OUTWARD + OVERLAP) / 2, z=PLATE_THICKNESS / 2 - RIB_HEIGHT / 2)
ribs = s3d.at(ribs, on=[s3d.Frame((-RIB_SPACING / 2, 0, 0)), s3d.Frame((RIB_SPACING / 2, 0, 0))])
s3d.join(base, ribs)
# Side-facing blind hole, located at the plate's forward side and centred in thickness.
s3d.hole(base, HOLE_DIAMETER, depth=PLATE_THICKNESS / 2, on=s3d.Frame((0, PLATE_DEPTH / 2, PLATE_THICKNESS / 2), normal=(0, -1, 0)))
# Mounting holes are parallel to Y and pass through the plate.
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING).turn(rx=90))
s3d.fillet(base, FILLET_RADIUS, edges="side")