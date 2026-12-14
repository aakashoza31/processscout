import sand3d as s3d

PLATE_DIAMETER = 90.0
PLATE_THICKNESS = 8.0
TAB_WIDTH = 12.0
TAB_HEIGHT = 6.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 5.0
CHAMFER_DISTANCE = 2.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = BOSS_HEIGHT + 2.0
HEX_ARRAY_RADIUS = BOSS_DIAMETER / 2 + 5.0
RIB_WIDTH = 6.0
RIB_THICKNESS = 3.0
SIDES_APPROX = 30
CUTTER_EXTRA_DEPTH = PLATE_THICKNESS + BOSS_HEIGHT + RIB_THICKNESS

plate = s3d.extrude("plate", s3d.polygon(SIDES_APPROX, PLATE_DIAMETER), PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="side", angle=45)
tab = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_HEIGHT, PLATE_THICKNESS), y=PLATE_DIAMETER / 2 - TAB_WIDTH / 2, z=0)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, tab, boss)
holes = s3d.ring(6, HEX_ARRAY_RADIUS)
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=holes)
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=(0, 0))
rib1 = s3d.at(s3d.box("longitudinal rib", RIB_WIDTH, PLATE_DIAMETER, RIB_THICKNESS), z=-RIB_THICKNESS)
rib2 = s3d.at(s3d.box("transverse rib", PLATE_DIAMETER, RIB_WIDTH, RIB_THICKNESS), z=-RIB_THICKNESS)
s3d.join(plate, rib1, rib2)
