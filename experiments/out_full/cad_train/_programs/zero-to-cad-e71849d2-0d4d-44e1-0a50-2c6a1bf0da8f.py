import sand3d as s3d

TRAY_LENGTH = 80.0
TRAY_WIDTH = 50.0
TRAY_DEPTH = 12.0
WALL_THICKNESS = 2.0
OUTER_FILLET = 1.0
CHANNEL_WIDTH = 15.0
CHANNEL_DEPTH = 4.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 18.0
NUM_HOLES = 3
EDGE_CHAMFER = 0.4

body = s3d.extrude("Tray", s3d.rect(TRAY_LENGTH, TRAY_WIDTH), TRAY_DEPTH)
s3d.fillet(body, OUTER_FILLET, edges="top")
cavity = s3d.at(s3d.extrude("Cavity", s3d.rect(TRAY_LENGTH - 2 * WALL_THICKNESS, TRAY_WIDTH - 2 * WALL_THICKNESS), TRAY_DEPTH), z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, HOLE_DIAMETER, depth=TRAY_WIDTH + 2 * WALL_THICKNESS, on=s3d.grid(NUM_HOLES, 1, HOLE_SPACING).turn(rx=90).move(z=TRAY_DEPTH / 2))
s3d.chamfer(body, EDGE_CHAMFER, angle=50)