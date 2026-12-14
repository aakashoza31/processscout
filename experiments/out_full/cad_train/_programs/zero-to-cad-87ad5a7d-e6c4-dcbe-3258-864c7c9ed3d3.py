import sand3d as s3d

PLATE_WIDTH = 80
PLATE_HEIGHT = 50
PLATE_THICKNESS = 8
BOSS_RADIUS = 12
BOSS_HEIGHT = 12
FILLET_RADIUS_BOSS = 2
HOLE_DIAMETER = 5.2
HOLE_OFFSET = 20
CHAMFER_SIZE = 1
RIB_WIDTH = 10
RIB_HEIGHT = 4
RIB_OFFSET = 15

flange = s3d.extrude("Flange", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
boss = s3d.revolve("Boss", [(0, 0), (BOSS_RADIUS, 0), (BOSS_RADIUS, BOSS_HEIGHT - FILLET_RADIUS_BOSS), (BOSS_RADIUS - FILLET_RADIUS_BOSS, BOSS_HEIGHT), (0, BOSS_HEIGHT)])
boss = s3d.at(boss, z=PLATE_THICKNESS)
boss = s3d.join(flange, boss)
s3d.hole(flange, HOLE_DIAMETER, on=s3d.grid(2, 1, 2 * HOLE_OFFSET), depth=PLATE_THICKNESS)
rib_length = PLATE_HEIGHT - 2 * RIB_OFFSET
rib = s3d.box("UndersideRib", RIB_WIDTH, rib_length, RIB_HEIGHT)
rib = s3d.at(rib, z=-RIB_HEIGHT)
s3d.join(flange, rib)