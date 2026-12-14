import sand3d as s3d

OUTER_DIAMETER = 80.0
PLATE_THICKNESS = 5.0
CENTRAL_HOLE_DIAMETER = 20.0
RAISED_ANNULUS_WIDTH = 15.0
RAISED_ANNULUS_HEIGHT = 2.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 6.0
SLOT_OFFSET_RADIUS = (OUTER_DIAMETER / 2) - (SLOT_WIDTH / 2) - 5.0
CHAMFER_DISTANCE = 2.0
RIB_WIDTH = 4.0
RIB_DEPTH = 8.0
RIB_HEIGHT = 3.0

base = s3d.at(s3d.cylinder("plate", OUTER_DIAMETER, PLATE_THICKNESS), z=0.5)
s3d.hole(base, CENTRAL_HOLE_DIAMETER)
annulus_outer_diameter = CENTRAL_HOLE_DIAMETER + 2 * RAISED_ANNULUS_WIDTH
annulus = s3d.tube("raised annulus", annulus_outer_diameter, CENTRAL_HOLE_DIAMETER, RAISED_ANNULUS_HEIGHT)
annulus = s3d.at(annulus, z=PLATE_THICKNESS + 0.5)
s3d.join(base, annulus)
rib_center_radius = OUTER_DIAMETER / 2 - RIB_DEPTH / 2
rib = s3d.box("rib", RIB_WIDTH, RIB_DEPTH, PLATE_THICKNESS + RAISED_ANNULUS_HEIGHT + 0.5)
ribs = s3d.at(rib, on=s3d.ring(4, rib_center_radius, start=45), z=-0.5)
s3d.join(base, ribs)