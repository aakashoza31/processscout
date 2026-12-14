import sand3d as s3d

COVER_DIAMETER = 80.0
COVER_THICKNESS = 8.0
WALL_THICKNESS = 2.5
RIB_HEIGHT = 3.0
RIB_WIDTH = 6.0
POCKET_DIAMETER = 30.0
POCKET_DEPTH = 4.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 50.0
CHAMFER_SIZE = 1.0

cover = s3d.cylinder("Cover", COVER_DIAMETER, COVER_THICKNESS)
s3d.pocket(cover, s3d.circle(POCKET_DIAMETER), depth=POCKET_DEPTH, on=cover.face("bottom"))
s3d.hole(cover, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING))
rib_outer_radius = COVER_DIAMETER / 2 - WALL_THICKNESS / 2
rib_inner_radius = rib_outer_radius - RIB_WIDTH
rib = s3d.tube("Peripheral rib", 2 * rib_outer_radius, 2 * rib_inner_radius, RIB_HEIGHT)
rib = s3d.at(rib, z=COVER_THICKNESS - RIB_HEIGHT)
s3d.chamfer(cover, CHAMFER_SIZE, edges="all", angle=30.0)
s3d.chamfer(rib, CHAMFER_SIZE, edges="all", angle=30.0)