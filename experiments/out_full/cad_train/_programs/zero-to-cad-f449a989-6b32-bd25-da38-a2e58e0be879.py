import sand3d as s3d

JAW_HEIGHT = 40
OUTER_RADIUS = 25
THICKNESS = 8
BOSS_RADIUS = 10
BOSS_HEIGHT = 20
FILLET_RADIUS = 6
SLOT_WIDTH = 6
SLOT_LENGTH = 30
SLOT_DEPTH = OUTER_RADIUS - THICKNESS - 2
HOLE_DIA = 5
HOLE_SPACING = 20
RIB_HEIGHT = 5
RIB_WIDTH = 6
RIB_DEPTH = 3

jaw = s3d.at(s3d.cylinder("Jaw", 2 * OUTER_RADIUS, JAW_HEIGHT), x=-1.5)
s3d.fillet(jaw, FILLET_RADIUS, edges="top bottom")
slot = s3d.at(s3d.box("slot cutter", SLOT_DEPTH, SLOT_WIDTH, SLOT_LENGTH), x=OUTER_RADIUS - SLOT_DEPTH / 2 - 1.5, z=5)
s3d.cut(jaw, slot)
s3d.hole(jaw, HOLE_DIA, on=s3d.grid(2, 1, HOLE_SPACING).move(x=-1.5))
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), x=OUTER_RADIUS - RIB_DEPTH + RIB_WIDTH / 2 - 1.5, y=RIB_DEPTH / 2, z=RIB_HEIGHT / 2)
s3d.join(jaw, rib)