import sand3d as s3d
WIDTH = 482.6
HEIGHT = 762.0
DEPTH = 635.0
WALL = 50.8
panel = s3d.box("top panel", WIDTH, WALL, DEPTH)
panel = s3d.at(panel, y=HEIGHT / 2 - WALL / 2, z=DEPTH / 2)
bottom = s3d.box("bottom panel", WIDTH, WALL, DEPTH)
bottom = s3d.at(bottom, y=-HEIGHT / 2 + WALL / 2, z=DEPTH / 2)
upright = s3d.box("side upright", WALL, HEIGHT - 2 * WALL, DEPTH)
left = s3d.at(s3d.copy(upright), x=-WIDTH / 2 + WALL / 2, z=DEPTH / 2)
right = s3d.at(upright, x=WIDTH / 2 - WALL / 2, z=DEPTH / 2)
divider = s3d.box("central divider", WALL, HEIGHT - 2 * WALL, DEPTH)
divider = s3d.at(divider, z=DEPTH / 2)
s3d.join(panel, bottom, left, right, divider)