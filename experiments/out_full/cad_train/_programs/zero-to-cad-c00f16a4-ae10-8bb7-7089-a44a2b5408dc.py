import sand3d as s3d

OUTER_RADIUS = 40
INNER_RADIUS = 30
HEIGHT = 30
INLET_RADIUS = 8
INLET_OFFSET = OUTER_RADIUS - INLET_RADIUS - 2
FILLET_RADIUS = 1.0

shell = s3d.cylinder("shell", 2 * OUTER_RADIUS, HEIGHT)
s3d.hole(shell, 2 * INNER_RADIUS)
s3d.hole(shell, 2 * INLET_RADIUS, on=(INLET_OFFSET, 0))
s3d.fillet(shell, FILLET_RADIUS, edges="cut")