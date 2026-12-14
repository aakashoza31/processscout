import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 100.0
PLATE_THICKNESS = 5.0
VERTICAL_WIDTH = 30.0
HORIZONTAL_WIDTH = 30.0
BOSS_RADIUS = 15.0
BOSS_HEIGHT = 8.0
HOLE_OFFSET = 30.0
HOLE_DIAMETER = 12.0
EDGE_CHAMFER = 1.0
RIB_WIDTH = 4.0
RIB_LENGTH = 30.0
RIB_HEIGHT = 2.0
RIB_OFFSET_FROM_CENTER = 15.0
RIB_OVERLAP = 0.01

base = s3d.extrude("cross plate", s3d.poly([(-VERTICAL_WIDTH / 2, -PLATE_LENGTH / 2), (VERTICAL_WIDTH / 2, -PLATE_LENGTH / 2), (VERTICAL_WIDTH / 2, -HORIZONTAL_WIDTH / 2), (PLATE_WIDTH / 2, -HORIZONTAL_WIDTH / 2), (PLATE_WIDTH / 2, HORIZONTAL_WIDTH / 2), (VERTICAL_WIDTH / 2, HORIZONTAL_WIDTH / 2), (VERTICAL_WIDTH / 2, PLATE_LENGTH / 2), (-VERTICAL_WIDTH / 2, PLATE_LENGTH / 2), (-VERTICAL_WIDTH / 2, HORIZONTAL_WIDTH / 2), (-PLATE_WIDTH / 2, HORIZONTAL_WIDTH / 2), (-PLATE_WIDTH / 2, -HORIZONTAL_WIDTH / 2), (-VERTICAL_WIDTH / 2, -HORIZONTAL_WIDTH / 2)]), PLATE_THICKNESS)
boss = s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT - EDGE_CHAMFER)
boss = s3d.at(boss, z=PLATE_THICKNESS)
top = s3d.cone("boss bevel", BOSS_RADIUS * 2, EDGE_CHAMFER, d2=BOSS_RADIUS * 2 - EDGE_CHAMFER * 2)
top = s3d.at(top, z=PLATE_THICKNESS + BOSS_HEIGHT - EDGE_CHAMFER)
s3d.join(base, boss, top)
rib_center = RIB_OFFSET_FROM_CENTER + RIB_WIDTH / 2 - RIB_OVERLAP / 2
rib_a = s3d.box("vertical ribs", RIB_WIDTH + RIB_OVERLAP, RIB_LENGTH, RIB_HEIGHT)
rib_a = s3d.at(rib_a, x=rib_center, z=PLATE_THICKNESS)
rib_b = s3d.transform(s3d.copy(rib_a), mirror="x")
rib_c = s3d.box("horizontal ribs", RIB_LENGTH, RIB_WIDTH + RIB_OVERLAP, RIB_HEIGHT)
rib_c = s3d.at(rib_c, y=rib_center, z=PLATE_THICKNESS)
rib_d = s3d.transform(s3d.copy(rib_c), mirror="y")
s3d.join(base, rib_a, rib_b, rib_c, rib_d)