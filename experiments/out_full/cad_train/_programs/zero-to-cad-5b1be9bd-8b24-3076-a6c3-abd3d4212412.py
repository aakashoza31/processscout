import sand3d as s3d

JAW_LENGTH = 80.0
JAW_HEIGHT = 30.0
FRONT_PLATE_THK = 4.0
RIB_HEIGHT = 12.0
RIB_WIDTH = 8.0
JAW_SLOT_WIDTH = 20.0
JAW_SLOT_DEPTH = 6.0
SLOT_CUT_DEPTH = FRONT_PLATE_THK
INSERT_DIAMETER = 10.0
INSERT_DEPTH = 6.0
INSERT_THREAD_DEPTH = 4.0
WALL_THICKNESS = 2.0
CHAMFER_LEN = 0.8

rib_y = -(JAW_HEIGHT / 2 - RIB_WIDTH / 2)
base = s3d.box("Jaw", JAW_LENGTH, JAW_HEIGHT, FRONT_PLATE_THK)
rib = s3d.at(s3d.box("Rear rib", JAW_LENGTH, RIB_WIDTH, RIB_HEIGHT), y=rib_y)
s3d.join(base, rib)
pocket = s3d.at(s3d.cylinder("Insert pocket tool", INSERT_DIAMETER, INSERT_DEPTH), y=rib_y)
s3d.cut(base, pocket)
boss = s3d.at(s3d.cylinder("Insert boss", INSERT_DIAMETER - 2 * WALL_THICKNESS, INSERT_THREAD_DEPTH), y=rib_y)
s3d.join(base, boss)
s3d.chamfer(base, CHAMFER_LEN, edges="top")