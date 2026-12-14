import sand3d as s3d

COVER_LENGTH = 80
COVER_WIDTH = 50
THICKNESS = 5
CORNER_RADIUS = 4
RIB_WIDTH = 2
RIB_HEIGHT = 2
MOUNTING_HOLE_DIAMETER = 8
MOUNTING_HOLE_DEPTH = 3
CHAMFER_DIST = 0.5
BOSS_DIAMETER = 10
BOSS_HEIGHT = 2

cover = s3d.extrude("CoverBase", s3d.rect(COVER_LENGTH, COVER_WIDTH, r=CORNER_RADIUS), THICKNESS)
rib_length = COVER_LENGTH - 2 * CORNER_RADIUS
rib_span = COVER_WIDTH - 2 * CORNER_RADIUS
rib_y = COVER_WIDTH / 2 - RIB_WIDTH / 2 - CORNER_RADIUS
rib_x = COVER_LENGTH / 2 - RIB_WIDTH / 2 - CORNER_RADIUS
rib_z = THICKNESS
rib_top = s3d.at(s3d.box("LongRibTop", rib_length, RIB_WIDTH, RIB_HEIGHT), y=rib_y, z=rib_z)
rib_bottom = s3d.at(s3d.box("LongRibBottom", rib_length, RIB_WIDTH, RIB_HEIGHT), y=-rib_y, z=rib_z)
rib_right = s3d.at(s3d.box("ShortRibRight", RIB_WIDTH, rib_span, RIB_HEIGHT), x=rib_x, z=rib_z)
rib_left = s3d.at(s3d.box("ShortRibLeft", RIB_WIDTH, rib_span, RIB_HEIGHT), x=-rib_x, z=rib_z)
s3d.join(cover, rib_top, rib_bottom, rib_right, rib_left)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=THICKNESS)
s3d.join(cover, boss)
s3d.hole(cover, MOUNTING_HOLE_DIAMETER, depth=MOUNTING_HOLE_DEPTH, on=(0, 0, THICKNESS + BOSS_HEIGHT))
s3d.chamfer(cover, CHAMFER_DIST, edges="side", angle=30)