import sand3d as s3d
OUTER_RADIUS = 45
HUB_RADIUS = 15
DISC_THICKNESS = 10
HUB_HEIGHT = 10
GROOVE_WIDTH = 2
GROOVE_DEPTH = 3
CHAMFER_DIST = 0.5
HOLE_DIAMETER = 5
HOLE_COUNT = 6
HOLE_RADIUS = (OUTER_RADIUS + HUB_RADIUS) / 2
RIB_WIDTH = 6
RIB_HEIGHT = 4
RIB_LENGTH = 20
BOSS_RADIUS = 8
BOSS_HEIGHT = 5
base = s3d.cylinder("Impeller", 2 * OUTER_RADIUS, DISC_THICKNESS)
s3d.chamfer(base, CHAMFER_DIST, edges="top bottom", angle=30)
groove_tool = s3d.at(s3d.cylinder("Groove cutter", 2 * (OUTER_RADIUS - GROOVE_DEPTH), GROOVE_WIDTH), z=(DISC_THICKNESS - GROOVE_WIDTH) / 2)
s3d.cut(base, groove_tool)
s3d.hole(base, HOLE_DIAMETER, depth=DISC_THICKNESS, on=s3d.ring(HOLE_COUNT, HOLE_RADIUS, on=base.face("top")))
rib_center_y = OUTER_RADIUS - RIB_WIDTH / 2 - 5
rib = s3d.at(s3d.box("Rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), y=rib_center_y, z=DISC_THICKNESS)
s3d.join(base, rib)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=DISC_THICKNESS)
s3d.join(base, boss)