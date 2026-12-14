import sand3d as s3d

LENGTH = 80.0
WIDTH = 40.0
HEIGHT = 12.0
WALL_THICKNESS = 2.0
CHAMFER_SIZE = 0.5
RIB_THICKNESS = 2.0
RIB_SPACING = 10.0
HOLE_DIAMETER = 4.0
HOLE_ROWS = 3
HOLE_COLS = 4
NOTCH_WIDTH = 10.0
NOTCH_HEIGHT = 6.0

body_profile = s3d.poly([(-LENGTH / 2, -WIDTH / 2), (LENGTH / 2, -WIDTH / 2), (LENGTH / 2, WIDTH / 2), (-LENGTH / 2, WIDTH / 2)], chamfer=CHAMFER_SIZE)
body = s3d.extrude("Body", body_profile, HEIGHT)
notch = s3d.box("Notch", NOTCH_WIDTH, NOTCH_HEIGHT, HEIGHT + 2 * (WALL_THICKNESS + HEIGHT - 2 * WALL_THICKNESS))
notch = s3d.at(notch, z=-WALL_THICKNESS - (HEIGHT - 2 * WALL_THICKNESS))
s3d.cut(body, notch)
cavity = s3d.box("Cavity", LENGTH - 2 * WALL_THICKNESS, WIDTH - 2 * WALL_THICKNESS, HEIGHT - 2 * WALL_THICKNESS)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(body, cavity)
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, WIDTH - 2 * WALL_THICKNESS, HEIGHT - 2 * WALL_THICKNESS), on=s3d.grid(int((LENGTH - 2 * WALL_THICKNESS) / RIB_SPACING), 1, RIB_SPACING), z=-(HEIGHT - 2 * WALL_THICKNESS))
s3d.join(body, ribs)
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, (LENGTH - 2 * WALL_THICKNESS) / (HOLE_COLS + 1), (WIDTH - 2 * WALL_THICKNESS) / (HOLE_ROWS + 1)))