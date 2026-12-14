import sand3d as s3d
import math

WIDTH = 80.0
HEIGHT = 50.0
OUTER_THICKNESS = 5.0
SHELL_THICKNESS = 1.0
HEX_SLOT_SIDE = 4.0
MARGIN = 5.0
MOUNT_HOLE_DIA = 5.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 10.0
CHAMFER_DIST = 0.5
HEX_ROWS = 4
HEX_COLS = 6
PITCH_X = HEX_SLOT_SIDE * 1.5
PITCH_Y = HEX_SLOT_SIDE * math.sqrt(3)

base = s3d.at(s3d.box("Perforated shell", WIDTH, HEIGHT, OUTER_THICKNESS), z=SHELL_THICKNESS)
cavity = s3d.at(s3d.box("Shell cavity", WIDTH - 2 * SHELL_THICKNESS, HEIGHT - 2 * SHELL_THICKNESS, OUTER_THICKNESS - 2 * SHELL_THICKNESS), z=2 * SHELL_THICKNESS)
s3d.cut(base, cavity)
rib = s3d.at(s3d.box("Center rib", WIDTH - 2 * MARGIN, RIB_THICKNESS, RIB_HEIGHT), z=0)
s3d.join(base, rib)
s3d.hole(base, HEX_SLOT_SIDE, on=s3d.grid(HEX_COLS, HEX_ROWS, PITCH_X, PITCH_Y, stagger=True))
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, WIDTH - 2 * MARGIN, HEIGHT - 2 * MARGIN))
s3d.chamfer(base, CHAMFER_DIST, angle=45)