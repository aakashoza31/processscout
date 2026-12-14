import sand3d as s3d

HALF_WIDTH = 35
WALL_THICKNESS = 2
PLATE_THICKNESS = 2
BODY_HEIGHT = 68
HOLE_HEIGHT = 64
HOLE_OUTER_RADIUS = 3
HOLE_INNER_RADIUS = 1.5
CORNER_BLOCK_WIDTH = 5
CORNER_BLOCK_HEIGHT = 30
CORNER_OFFSET = 28

shell = s3d.box("Housing", 2 * HALF_WIDTH, 2 * HALF_WIDTH, PLATE_THICKNESS + BODY_HEIGHT)
s3d.pocket(shell, s3d.rect(2 * (HALF_WIDTH - WALL_THICKNESS), 2 * (HALF_WIDTH - WALL_THICKNESS)), depth=BODY_HEIGHT, on=shell.face("top"))
# Wall openings are conical through holes from the outside of each wall.
cone_tool = s3d.cone("Tapered hole tool", 2 * HOLE_OUTER_RADIUS, WALL_THICKNESS, d2=2 * HOLE_INNER_RADIUS)
# Orient each cone radially at the centre of a wall, with its small end inwards.
frames = [s3d.Frame((HALF_WIDTH - WALL_THICKNESS / 2, 0, HOLE_HEIGHT), normal=(1, 0, 0)), s3d.Frame((-HALF_WIDTH + WALL_THICKNESS / 2, 0, HOLE_HEIGHT), normal=(-1, 0, 0)), s3d.Frame((0, HALF_WIDTH - WALL_THICKNESS / 2, HOLE_HEIGHT), normal=(0, 1, 0)), s3d.Frame((0, -HALF_WIDTH + WALL_THICKNESS / 2, HOLE_HEIGHT), normal=(0, -1, 0))]
s3d.cut(shell, s3d.at(cone_tool, on=frames))
corner = s3d.box("Internal corner block", CORNER_BLOCK_WIDTH, CORNER_BLOCK_WIDTH, CORNER_BLOCK_HEIGHT)
corner = s3d.at(corner, x=CORNER_OFFSET, y=CORNER_OFFSET, z=PLATE_THICKNESS)
corners = [corner, s3d.transform(s3d.copy(corner), mirror="x"), s3d.transform(s3d.copy(corner), mirror="y"), s3d.transform(s3d.copy(corner), mirror="x")]
# Move the final reflected corner to the diagonally opposite position.
corners[3] = s3d.transform(corners[3], mirror="y")
s3d.join(shell, corners)