import sand3d as s3d
LENGTH = 177.8
WIDTH = 76.2
HEIGHT = 45.72
WALL = 2.54
OPENING_WIDTH = 21.844
OPENING_HEIGHT = 17.526
REAR_OPENING_WIDTH = 31.75
REAR_OPENING_HEIGHT = 25.908
body = s3d.box("Enclosure", LENGTH, WIDTH, HEIGHT)
cavity = s3d.at(s3d.box("Internal cavity", LENGTH - 2 * WALL, WIDTH - 2 * WALL, HEIGHT - 2 * WALL), z=WALL)
s3d.cut(body, cavity)
front = s3d.at(s3d.box("Front opening", 3 * WALL, OPENING_WIDTH, OPENING_HEIGHT), x=-LENGTH / 2 + WALL / 2, y=0, z=(HEIGHT - OPENING_HEIGHT) / 2)
s3d.cut(body, front)
rear = s3d.at(s3d.box("Rear opening", 3 * WALL, REAR_OPENING_WIDTH, REAR_OPENING_HEIGHT), x=LENGTH / 2 - WALL / 2, y=0, z=(HEIGHT - REAR_OPENING_HEIGHT) / 2)
s3d.cut(body, rear)