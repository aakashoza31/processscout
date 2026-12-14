import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 8.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 12.0
RIB_SPACING = 15.0
WALL_THICKNESS = 1.5
CHAMFER_SIZE = 0.8
HOLE_DIAMETER = 4.0
HOLE_OFFSET_X = 20.0
HOLE_OFFSET_Y = 15.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 5.0

plate = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE, edges="side", angle=45)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS / 2)
s3d.join(plate, boss)
rib_count_x = int((PLATE_LENGTH - RIB_SPACING) / RIB_SPACING)
rib_count_y = int((PLATE_WIDTH - RIB_SPACING) / RIB_SPACING)
ribs_x = s3d.at(s3d.box("longitudinal rib", RIB_WIDTH, RIB_HEIGHT, PLATE_THICKNESS), on=s3d.grid(rib_count_x, 1, RIB_SPACING).move(y=PLATE_WIDTH / 2 + RIB_HEIGHT / 2), z=PLATE_THICKNESS / 2)
ribs_x_other = s3d.at(s3d.box("longitudinal rib opposite", RIB_WIDTH, RIB_HEIGHT, PLATE_THICKNESS), on=s3d.grid(rib_count_x, 1, RIB_SPACING).move(y=-(PLATE_WIDTH / 2 + RIB_HEIGHT / 2)), z=PLATE_THICKNESS / 2)
ribs_y = s3d.at(s3d.box("side rib", RIB_HEIGHT, RIB_WIDTH, PLATE_THICKNESS), on=s3d.grid(1, rib_count_y, 0, RIB_SPACING).move(x=PLATE_LENGTH / 2 + RIB_HEIGHT / 2), z=PLATE_THICKNESS / 2)
ribs_y_other = s3d.at(s3d.box("side rib opposite", RIB_HEIGHT, RIB_WIDTH, PLATE_THICKNESS), on=s3d.grid(1, rib_count_y, 0, RIB_SPACING).move(x=-(PLATE_LENGTH / 2 + RIB_HEIGHT / 2),), z=PLATE_THICKNESS / 2)
s3d.join(plate, ribs_x, ribs_x_other, ribs_y, ribs_y_other)
cavity = s3d.at(s3d.box("internal cavity", PLATE_LENGTH - 2 * WALL_THICKNESS, PLATE_WIDTH - 2 * WALL_THICKNESS, PLATE_THICKNESS - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(plate, cavity)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET_X, 2 * HOLE_OFFSET_Y))