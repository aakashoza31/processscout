import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 8.0
BOSS_SIZE = 30.0
BOSS_HEIGHT = 5.0
HOLE_DIAMETER = 12.0
HOLE_DEPTH = 4.0
HOLE_SPACING = 20.0
CHAMFER_DIST = 1.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_OVERLAP = CHAMFER_DIST / 100.0
BOOLEAN_CLEARANCE = CHAMFER_DIST

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, chamfer=CHAMFER_DIST), PLATE_THICKNESS)
boss = s3d.at(s3d.extrude("boss", s3d.rect(BOSS_SIZE, BOSS_SIZE, chamfer=CHAMFER_DIST), BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(2, 1, HOLE_SPACING))
rib_outer = s3d.cylinder("rib outer", BOSS_SIZE + 2 * RIB_WIDTH, RIB_HEIGHT)
rib_inner = s3d.cylinder("rib inner", BOSS_SIZE - 2 * RIB_OVERLAP, RIB_HEIGHT + BOOLEAN_CLEARANCE)
rib_inner = s3d.at(rib_inner, z=-BOOLEAN_CLEARANCE / 2)
s3d.cut(rib_outer, rib_inner)
rib = s3d.at(rib_outer, z=PLATE_THICKNESS + BOSS_HEIGHT - RIB_OVERLAP)
s3d.join(plate, rib)