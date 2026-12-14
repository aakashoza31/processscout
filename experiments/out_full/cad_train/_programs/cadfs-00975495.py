import sand3d as s3d

SHELF_HALF_LENGTH = 50.0
SHELF_HALF_WIDTH = 17.28
END_WALL_EXTENSION = 5.0
END_WALL_HALF_WIDTH = 12.28
SHELF_THICKNESS = 5.0
SHELF_OFFSET = 25.0
WALL_HALF_WIDTH = 28.94
WALL_HALF_HEIGHT = 38.59
WALL_THICKNESS = SHELF_THICKNESS
SMALL_HOLE_OFFSET = 17.5
SMALL_HOLE_RADIUS = 2.1
LARGE_HOLE_RADIUS = 4.5
LARGE_HOLE_Y = 8.0

shelf = s3d.box("shelf", 2 * SHELF_HALF_LENGTH, 2 * SHELF_HALF_WIDTH, SHELF_THICKNESS)
shelf = s3d.at(shelf, z=WALL_HALF_HEIGHT + SHELF_OFFSET)
extensions = s3d.at(s3d.box("shelf_end", END_WALL_EXTENSION, 2 * END_WALL_HALF_WIDTH, SHELF_THICKNESS), x=SHELF_HALF_LENGTH + END_WALL_EXTENSION / 2, z=WALL_HALF_HEIGHT + SHELF_OFFSET)
extension_image = s3d.transform(s3d.copy(extensions), mirror="x")
s3d.join(shelf, extensions, extension_image)
wall = s3d.box("side_wall", WALL_THICKNESS, 2 * WALL_HALF_WIDTH, 2 * WALL_HALF_HEIGHT)
wall = s3d.at(wall, x=SHELF_HALF_LENGTH + WALL_THICKNESS / 2)
wall_image = s3d.transform(s3d.copy(wall), mirror="x")
s3d.join(shelf, wall, wall_image)
s3d.hole(shelf, 2 * SMALL_HOLE_RADIUS, on=s3d.grid(2, 1, 2 * SMALL_HOLE_OFFSET).move(z=WALL_HALF_HEIGHT + SHELF_OFFSET + SHELF_THICKNESS / 2))
s3d.hole(shelf, 2 * LARGE_HOLE_RADIUS, on=s3d.Frame((0, LARGE_HOLE_Y, WALL_HALF_HEIGHT + SHELF_OFFSET + SHELF_THICKNESS / 2)))