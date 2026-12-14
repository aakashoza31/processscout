import sand3d as s3d
LENGTH = 100.0
WIDTH = 20.0
HEIGHT = 15.0
WALL_THICKNESS = 3.0
CHAMFER = 0.5
rail = s3d.extrude("WallMountRail", s3d.rect(WIDTH, HEIGHT, chamfer=CHAMFER), LENGTH)
cavity = s3d.extrude("Cavity", s3d.rect(WIDTH - 2 * WALL_THICKNESS, HEIGHT - 2 * WALL_THICKNESS, chamfer=CHAMFER), LENGTH)
rail = s3d.cut(rail, cavity)