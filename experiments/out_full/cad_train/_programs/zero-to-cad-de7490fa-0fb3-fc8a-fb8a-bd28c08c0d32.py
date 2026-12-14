import sand3d as s3d

LENGTH = 80.0
WIDTH = 60.0
HEIGHT = 20.0
WALL_THICKNESS = 2.0
RIB_WIDTH = 30.0
RIB_DEPTH = 15.0
RIB_HEIGHT = HEIGHT - 3 * WALL_THICKNESS
POCKET_WIDTH = 20.0
POCKET_HEIGHT = 10.0
POCKET_DEPTH = WALL_THICKNESS - 0.5
CHAMFER_DIST = 0.5
PENETRATION = 0.1

shell = s3d.at(s3d.box("Shell", LENGTH, WIDTH, HEIGHT), z=-HEIGHT / 2)
cavity = s3d.at(s3d.box("Cavity", LENGTH - 2 * WALL_THICKNESS, WIDTH - 2 * WALL_THICKNESS, HEIGHT + WALL_THICKNESS), z=-HEIGHT / 2)
s3d.cut(shell, cavity)
pocket_tool = s3d.at(s3d.box("Pocket cutter", POCKET_WIDTH, POCKET_DEPTH + WALL_THICKNESS, POCKET_HEIGHT), y=-WIDTH / 2 + POCKET_DEPTH / 2, z=-POCKET_HEIGHT / 2)
s3d.cut(shell, pocket_tool)
s3d.chamfer(shell, CHAMFER_DIST, edges="Shell.side")
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT + 2 * PENETRATION), z=-HEIGHT / 2 - PENETRATION)
