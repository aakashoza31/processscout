import sand3d as s3d

COVER_WIDTH = 80.0
COVER_DEPTH = 60.0
COVER_THICKNESS = 8.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 6.0
HOLE_DIAMETER = 4.0
HOLE_INSET = 10.0
FILLET_RADIUS = 2.0
WALL_THICKNESS = 2.0
CAVITY_DEPTH = 4.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 30.0
RIB_THICKNESS = 2.0

inner_width = COVER_WIDTH - 2 * WALL_THICKNESS
inner_depth = COVER_DEPTH - 2 * WALL_THICKNESS
cover = s3d.box("Cover", COVER_WIDTH, COVER_DEPTH, COVER_THICKNESS)
s3d.pocket(cover, s3d.rect(inner_width, inner_depth), depth=CAVITY_DEPTH, on=cover.face("bottom"))
s3d.hole(cover, HOLE_DIAMETER, on=s3d.grid(2, 2, COVER_WIDTH - 2 * HOLE_INSET, COVER_DEPTH - 2 * HOLE_INSET))
s3d.fillet(cover, FILLET_RADIUS, edges="top")