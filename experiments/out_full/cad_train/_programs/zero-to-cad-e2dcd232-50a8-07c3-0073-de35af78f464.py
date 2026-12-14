import sand3d as s3d

LENGTH = 80.0
WIDTH = 30.0
HEIGHT = 20.0
WALL_THICKNESS = 3.0
SPLIT_GAP = 0.6
INLET_DIAMETER = 8.0
SPRAY_HOLE_DIAMETER = 2.0
SPRAY_ROWS = 2
SPRAY_COLS = 4
SPRAY_SPACING_X = 12.0
SPRAY_SPACING_Y = 8.0
CHAMFER_LEN = 0.5

body = s3d.extrude("FuelInjectorNozzle", s3d.rect(WIDTH, LENGTH, chamfer=CHAMFER_LEN), HEIGHT)
cavity = s3d.at(s3d.box("interior_cavity", WIDTH - 2 * WALL_THICKNESS, LENGTH - 2 * WALL_THICKNESS, HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
inlet = s3d.at(s3d.cylinder("inlet_cutter", INLET_DIAMETER, WIDTH + WALL_THICKNESS + 2.0), x=0, y=0, z=HEIGHT, ry=90)
s3d.cut(body, inlet)
s3d.hole(body, SPRAY_HOLE_DIAMETER, on=s3d.grid(SPRAY_COLS, SPRAY_ROWS, SPRAY_SPACING_X, SPRAY_SPACING_Y))
groove = s3d.at(s3d.box("split_groove", LENGTH + WALL_THICKNESS + 2.0, SPLIT_GAP, HEIGHT * 0.5), z=0)
s3d.cut(body, groove)