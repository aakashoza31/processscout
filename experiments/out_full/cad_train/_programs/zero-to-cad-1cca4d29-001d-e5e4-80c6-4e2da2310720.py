import sand3d as s3d

LENGTH = 80.0
WIDTH = 60.0
HEIGHT = 15.0
WALL_THICKNESS = 4.0
VENT_HOLE_DIA = 6.0
VENT_ROWS = 4
VENT_COLS = 5
FILLET_RADIUS = 0.2

vent_spacing_x = (LENGTH - 2 * WALL_THICKNESS) / (VENT_COLS + 1)
vent_spacing_z = (HEIGHT - 2 * WALL_THICKNESS) / (VENT_ROWS + 1)
body = s3d.box("Vented shell", LENGTH, WIDTH, HEIGHT)
s3d.cut(body, s3d.at(s3d.box("cavity", LENGTH - 2 * WALL_THICKNESS, WIDTH - 2 * WALL_THICKNESS, HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS))
vent_plane = s3d.Frame((0, 0, HEIGHT / 2), normal=(0, 1, 0), up=(0, 0, 1))
vents = s3d.grid(VENT_COLS, VENT_ROWS, vent_spacing_x, vent_spacing_z, on=vent_plane)
s3d.hole(body, VENT_HOLE_DIA, depth=WIDTH + 2 * WALL_THICKNESS, on=vents)
s3d.fillet(body, FILLET_RADIUS, edges="side")