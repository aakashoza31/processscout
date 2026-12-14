import sand3d as s3d
OUTER_RADIUS = 45
WALL_THICKNESS = 5
HEIGHT = 30
CENTRAL_HOLE_RADIUS = 12
FILLET_RADIUS = 2
RIB_SPACING = 10
RIB_THICKNESS = 2
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
LATTICE_HEIGHT = HEIGHT - 2 * WALL_THICKNESS
shell = s3d.extrude("shell", s3d.circle(2 * OUTER_RADIUS), HEIGHT)
s3d.hole(shell, 2 * INNER_RADIUS)
x_ribs = s3d.at(s3d.box("x rib", RIB_THICKNESS, 2 * INNER_RADIUS, LATTICE_HEIGHT), on=s3d.grid(7, 1, RIB_SPACING), z=WALL_THICKNESS)
y_ribs = s3d.at(s3d.box("y rib", 2 * INNER_RADIUS, RIB_THICKNESS, LATTICE_HEIGHT), on=s3d.grid(1, 7, 0, RIB_SPACING), z=WALL_THICKNESS)
s3d.join(shell, x_ribs, y_ribs)
s3d.fillet(shell, FILLET_RADIUS, edges="top")