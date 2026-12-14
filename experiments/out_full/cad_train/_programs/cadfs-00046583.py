import sand3d as s3d

HALF_LENGTH = 1825.625
HALF_WIDTH = 317.5
EXTENSION_X = 1863.725
EXTENSION_START_X = 1825.625
LEFT_EXTENSION_X = -1190.625
LOWER_Y = -901.7
DIAGONAL_Y = -568.95
DIAGONAL_X = -939.18
PLATE_THICKNESS = 38.1
DOWNSTAND_DEPTH = 876.3
EDGE_RISE = 95.25
EDGE_WIDTH = 38.1

main = s3d.at(s3d.extrude("main plate", s3d.rect(2 * HALF_LENGTH, 2 * HALF_WIDTH), PLATE_THICKNESS), x=-19.05, y=292.1, z=876.3)
right = s3d.at(s3d.extrude("right extension", s3d.rect(EXTENSION_X - HALF_LENGTH, 2 * HALF_WIDTH), PLATE_THICKNESS), x=(HALF_LENGTH + EXTENSION_X) / 2 - 19.05, y=292.1, z=876.3)
lower = s3d.at(s3d.extrude("lower left extension", s3d.rect(LEFT_EXTENSION_X + HALF_LENGTH, -HALF_WIDTH - LOWER_Y), PLATE_THICKNESS), x=(-HALF_LENGTH + LEFT_EXTENSION_X) / 2 - 19.05, y=(LOWER_Y - HALF_WIDTH) / 2 + 292.1, z=876.3)
diagonal = s3d.at(s3d.extrude("diagonal transition", s3d.poly([(LEFT_EXTENSION_X, DIAGONAL_Y), (LEFT_EXTENSION_X, -HALF_WIDTH), (DIAGONAL_X, -HALF_WIDTH)]), PLATE_THICKNESS), x=-19.05, y=292.1, z=876.3)
downstand = s3d.at(s3d.extrude("right downstand", s3d.rect(EXTENSION_X - EXTENSION_START_X, 2 * HALF_WIDTH), DOWNSTAND_DEPTH), x=(EXTENSION_X + EXTENSION_START_X) / 2 - 19.05, y=292.1, z=0)
long_edge = s3d.at(s3d.extrude("long raised edge", s3d.rect(EXTENSION_X + HALF_LENGTH, EDGE_WIDTH), EDGE_RISE), x=(EXTENSION_X - HALF_LENGTH) / 2 - 19.05, y=HALF_WIDTH - EDGE_WIDTH / 2 + 292.1, z=914.4)
left_edge = s3d.at(s3d.extrude("left raised edge", s3d.rect(EDGE_WIDTH, HALF_WIDTH - EDGE_WIDTH - LOWER_Y), EDGE_RISE), x=-HALF_LENGTH + EDGE_WIDTH / 2 - 19.05, y=(LOWER_Y + HALF_WIDTH - EDGE_WIDTH) / 2 + 292.1, z=914.4)
part = s3d.join(main, right, lower, diagonal, downstand, long_edge, left_edge)