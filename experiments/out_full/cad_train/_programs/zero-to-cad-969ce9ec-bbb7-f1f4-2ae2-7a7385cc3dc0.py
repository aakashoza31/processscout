import sand3d as s3d

OUTER_RADIUS = 35.0
FLANGE_THICKNESS = 5.0
POCKET_RADIUS = 10.0
POCKET_DEPTH = 4.0
CHAMFER_DISTANCE = 0.8
HOLE_DIAMETER = 3.0
HOLE_PATTERN_RADIUS = 20.0
RIB_WIDTH = 3.0
RIB_HEIGHT = 2.0
RIB_SPACING = 22.0
BOSS_RADIUS = 5.0
BOSS_HEIGHT = 4.0
SLOT_WIDTH = 6.0
SLOT_DEPTH = 2.0
SLOT_OFFSET = OUTER_RADIUS - 8.0

base = s3d.extrude("Flange", s3d.circle(OUTER_RADIUS * 2), FLANGE_THICKNESS)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top")
s3d.pocket(base, s3d.circle(POCKET_RADIUS * 2), depth=POCKET_DEPTH, on=base.face("bottom"))
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(6, HOLE_PATTERN_RADIUS))
s3d.pocket(base, s3d.rect(SLOT_WIDTH, SLOT_DEPTH), depth=SLOT_DEPTH, on=base.face("top").move(x=SLOT_OFFSET))
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT), on=s3d.ring(6, RIB_SPACING), z=FLANGE_THICKNESS)
s3d.join(base, ribs)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), x=SLOT_OFFSET, z=FLANGE_THICKNESS)
s3d.join(base, boss)