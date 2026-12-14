import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
RIB_HEIGHT = 4.0
RIB_THICKNESS = 2.0
RIB_SPACING = 10.0
HOLE_DIAMETER = 12.0
HOLE_DEPTH = 5.0
CHAMFER_SIZE = 1.0
HOLE_RADIUS = PLATE_LENGTH * 0.05
NUM_RIBS_X = int((PLATE_LENGTH - 2 * RIB_SPACING) / RIB_SPACING) + 1
NUM_RIBS_Y = int((PLATE_WIDTH - 2 * RIB_SPACING) / RIB_SPACING) + 1
BOSS_RADIUS = HOLE_DIAMETER / 2
plate = s3d.at(s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS), z=5)
s3d.hole(plate, HOLE_RADIUS * 2)
ribs_x = s3d.at(s3d.box("rib_x", RIB_THICKNESS, RIB_HEIGHT, PLATE_THICKNESS), on=s3d.grid(NUM_RIBS_X, 1, RIB_SPACING).move(x=-RIB_SPACING / 2, y=PLATE_WIDTH / 2 + RIB_HEIGHT / 2), z=5)
ribs_x_other = s3d.at(s3d.box("rib_x_other", RIB_THICKNESS, RIB_HEIGHT, PLATE_THICKNESS), on=s3d.grid(NUM_RIBS_X, 1, RIB_SPACING).move(x=-RIB_SPACING / 2, y=-PLATE_WIDTH / 2 - RIB_HEIGHT / 2), z=5)
ribs_y = s3d.at(s3d.box("rib_y", RIB_HEIGHT, RIB_THICKNESS, PLATE_THICKNESS), on=s3d.grid(1, NUM_RIBS_Y, 0, RIB_SPACING).move(x=PLATE_LENGTH / 2 + RIB_HEIGHT / 2, y=-RIB_SPACING / 2), z=5)
ribs_y_other = s3d.at(s3d.box("rib_y_other", RIB_HEIGHT, RIB_THICKNESS, PLATE_THICKNESS), on=s3d.grid(1, NUM_RIBS_Y, 0, RIB_SPACING).move(x=-PLATE_LENGTH / 2 - RIB_HEIGHT / 2, y=-RIB_SPACING / 2), z=5)
s3d.join(plate, ribs_x, ribs_x_other, ribs_y, ribs_y_other)
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, HOLE_DEPTH), z=0)
s3d.join(plate, boss)