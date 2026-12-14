import sand3d as s3d
LENGTH = 80.0
WIDTH = 60.0
HEIGHT = 20.0
WALL = 1.0
RIB_THICK = 2.0
VENT_W = 5.0
VENT_H = 2.0
VENT_ROWS = 4
VENT_COLS = 6
VENT_DX = 8.0
VENT_DY = 4.0
MOUNT_DIA = 3.0
MOUNT_SPACING_X = 30.0
MOUNT_SPACING_Y = 20.0
CHAMFER = 0.5

body = s3d.box("Enclosure", LENGTH, WIDTH, HEIGHT)
cavity = s3d.box("Cavity", LENGTH - 2 * WALL, WIDTH - 2 * WALL, HEIGHT + 2 * WALL)
s3d.cut(body, cavity)
rib = s3d.at(s3d.box("Rib", RIB_THICK, LENGTH - 2 * WALL, RIB_THICK), x=LENGTH / 2 + RIB_THICK / 2, z=HEIGHT / 2 - RIB_THICK / 2)
s3d.join(body, rib)
vents = s3d.at(s3d.box("VentCutter", LENGTH + 2 * RIB_THICK, VENT_W, VENT_H), on=s3d.grid(VENT_COLS, VENT_ROWS, VENT_DX, VENT_DY).move(z=HEIGHT / 2))
s3d.cut(body, vents)
s3d.chamfer(body, CHAMFER, edges="side", angle=30)
