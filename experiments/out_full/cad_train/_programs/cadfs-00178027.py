import sand3d as s3d

PLATE_HALF_WIDTH = 55
PLATE_HALF_HEIGHT = 100
PLATE_THICKNESS = 10
UPPER_PLATE_OFFSET = 50
BOSS_RADIUS = 10
RIGHT_BOSS_HEIGHT = 40
LEFT_BOSS_HEIGHT = 19

plate_width = 2 * PLATE_HALF_WIDTH
plate_height = 2 * PLATE_HALF_HEIGHT
base_plate = s3d.box("BasePlate", plate_width, plate_height, PLATE_THICKNESS)
upper_plate = s3d.at(s3d.box("UpperPlate", plate_width, plate_height, PLATE_THICKNESS), z=UPPER_PLATE_OFFSET)
s3d.join(base_plate, upper_plate)
right_boss = s3d.at(s3d.cylinder("RightBoss", 2 * BOSS_RADIUS, RIGHT_BOSS_HEIGHT), x=PLATE_HALF_WIDTH, z=PLATE_THICKNESS)
left_boss = s3d.at(s3d.cylinder("LeftBoss", 2 * BOSS_RADIUS, LEFT_BOSS_HEIGHT), x=-PLATE_HALF_WIDTH, z=PLATE_THICKNESS)
s3d.join(base_plate, right_boss, left_boss)
