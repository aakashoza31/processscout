import sand3d as s3d

BASE_WIDTH = 23
BASE_LENGTH = 37
BASE_DEPTH = 6
TOWER_WIDTH = 4
TOWER_LENGTH = 7
TOWER_HEIGHT = 26
SIDE_EXTENSION_WIDTH = 4
END_EXTENSION_WIDTH = 3
END_EXTENSION_LENGTH = 5
TOWER_X_MIN = 9.5

plate = s3d.at(s3d.box("plate", BASE_WIDTH, BASE_LENGTH, BASE_DEPTH), x=-3.5)
side_step = s3d.at(s3d.box("side_step", SIDE_EXTENSION_WIDTH, 17, BASE_DEPTH), x=10)
end_step = s3d.at(s3d.box("end_step", END_EXTENSION_WIDTH, END_EXTENSION_LENGTH, BASE_DEPTH), x=13.5)
front_rib = s3d.at(s3d.box("front_rib", TOWER_WIDTH, TOWER_LENGTH, TOWER_HEIGHT - BASE_DEPTH), x=TOWER_X_MIN + TOWER_WIDTH / 2 - 15, y=8.5, z=BASE_DEPTH)
rear_rib = s3d.at(s3d.box("rear_rib", TOWER_WIDTH, TOWER_LENGTH, TOWER_HEIGHT - BASE_DEPTH), x=TOWER_X_MIN + TOWER_WIDTH / 2 - 15, y=-8.5, z=BASE_DEPTH)
s3d.join(plate, side_step, end_step, front_rib, rear_rib)