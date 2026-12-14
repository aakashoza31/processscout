import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 8.0
BOSS_RADIUS = 15.0
BOSS_HEIGHT = 12.0
BOSS_FILLET_RADIUS = 2.0
EDGE_CHAMFER = 0.8
HOLE_DIAMETER = 8.0
HOLE_COUNT = 8
HOLE_OFFSET = 6.0
RIB_WIDTH = 20.0
RIB_LENGTH = 10.0
RIB_DEPTH = 4.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=EDGE_CHAMFER), PLATE_THICKNESS)
s3d.at(plate, z=0)
# The source plate is centred about its mid-plane; sky3d prisms start at z=0.
s3d.transform(plate, z=-PLATE_THICKNESS / 2)
boss = s3d.revolve("Boss", [(0, 0), (BOSS_RADIUS, 0), (BOSS_RADIUS, BOSS_HEIGHT - BOSS_FILLET_RADIUS), (BOSS_RADIUS - BOSS_FILLET_RADIUS, BOSS_HEIGHT - BOSS_FILLET_RADIUS), (BOSS_RADIUS - BOSS_FILLET_RADIUS, BOSS_HEIGHT), (0, BOSS_HEIGHT)])
s3d.transform(boss, z=PLATE_THICKNESS / 2)
s3d.fillet(boss, BOSS_FILLET_RADIUS, edges="top")
s3d.join(plate, boss)
pocket = s3d.extrude("UndersidePocket", s3d.rect(RIB_WIDTH, RIB_LENGTH), RIB_DEPTH)
s3d.transform(pocket, z=-PLATE_THICKNESS / 2)
s3d.cut(plate, pocket)
left_right = s3d.grid(2, 2, PLATE_LENGTH - 2 * HOLE_OFFSET, (PLATE_WIDTH - 2 * HOLE_OFFSET) / 3).move(y=-(PLATE_WIDTH - 2 * HOLE_OFFSET) / 6)
# Four holes on each of the long edges, with corresponding upper and lower edge rows.
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * HOLE_OFFSET, (PLATE_WIDTH - 2 * HOLE_OFFSET) / 3).move(y=0))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, (PLATE_LENGTH - 2 * HOLE_OFFSET) / 3, PLATE_WIDTH - 2 * HOLE_OFFSET).move(x=0))