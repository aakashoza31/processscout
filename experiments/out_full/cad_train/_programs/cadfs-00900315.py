import sand3d as s3d

LENGTH = 45.37
WIDTH = 13.5
HEIGHT = 12.7
WALL = 2.54
EDGE_RADIUS = 5.08
EXTRUSION_OFFSET = 25.4

tray = s3d.box("Tray", LENGTH, WIDTH, HEIGHT)
cavity = s3d.at(s3d.box("Cavity", LENGTH - 2 * WALL, WIDTH - 2 * WALL, HEIGHT), z=WALL)
s3d.cut(tray, cavity)
s3d.chamfer(tray, EDGE_RADIUS, edges="top", angle=30)
