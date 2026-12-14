import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
CYLINDER_DIA = 30.0
CYLINDER_HEIGHT = 12.0
RIB_INSET = 5.0
RIB_HEIGHT = 3.0
INNER_CIRCLE_DIA = 10.0
BOSS_RADIUS = 5.0
BOSS_HEIGHT = 8.0
CHAMFER_SIZE = 0.8
BOSS_EDGE_OFFSET = 5.0
base_plate = s3d.extrude("BasePlate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
cylinder = s3d.at(s3d.cylinder("Cylinder", CYLINDER_DIA, CYLINDER_HEIGHT), x=0, y=0)
rib = s3d.at(s3d.extrude("Rib", s3d.rect(PLATE_LENGTH - 2 * RIB_INSET, PLATE_WIDTH - 2 * RIB_INSET, chamfer=CHAMFER_SIZE), RIB_HEIGHT), z=PLATE_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), x=PLATE_LENGTH / 2 - BOSS_RADIUS - BOSS_EDGE_OFFSET, y=0)
s3d.join(base_plate, cylinder, rib, boss)