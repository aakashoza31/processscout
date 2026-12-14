import sand3d as s3d

PLATE_WIDTH = 12
PLATE_HEIGHT = 226
PLATE_LENGTH = 560

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_LENGTH)
front = s3d.at(s3d.box("Front relief", PLATE_WIDTH / 2, PLATE_HEIGHT, 6), x=PLATE_WIDTH / 4, z=PLATE_LENGTH - 6)
rear = s3d.at(s3d.box("Rear relief", PLATE_WIDTH / 2, PLATE_HEIGHT, 6), x=PLATE_WIDTH / 4)
left = s3d.at(s3d.box("Left relief", PLATE_WIDTH / 2, 6, 25), x=-PLATE_WIDTH / 4, y=-PLATE_HEIGHT / 2 + 3)
s3d.cut(plate, front, rear, left)
