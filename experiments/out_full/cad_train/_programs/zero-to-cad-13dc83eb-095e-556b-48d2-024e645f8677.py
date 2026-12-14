import sand3d as s3d

COVER_WIDTH = 80.0
COVER_HEIGHT = 60.0
THICKNESS = 8.0
EDGE_FILLET_RADIUS = 4.0
CHAMFER_DISTANCE = 1.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 12.0
SCREW_HOLE_DIAMETER = 6.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_OFFSET = 10.0
SLOT_WIDTH = 12.0
SLOT_LENGTH = 40.0
SLOT_DEPTH = 4.0

cover = s3d.extrude("Cover", s3d.rect(COVER_WIDTH, COVER_HEIGHT, r=EDGE_FILLET_RADIUS), THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=THICKNESS)
s3d.join(cover, boss)
rib_length = COVER_HEIGHT - 2 * RIB_OFFSET
rib_x = COVER_WIDTH / 2 - RIB_WIDTH / 2
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, rib_length, RIB_HEIGHT), x=rib_x, z=THICKNESS - RIB_HEIGHT / 2)
s3d.join(cover, rib)
s3d.hole(cover, SCREW_HOLE_DIAMETER)
s3d.pocket(cover, s3d.rect(SLOT_WIDTH, SLOT_LENGTH), depth=SLOT_DEPTH, on=cover.face("top"))
s3d.chamfer(cover, CHAMFER_DISTANCE, angle=45)
