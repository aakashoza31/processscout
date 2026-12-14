import sand3d as s3d

DEPTH = 19.05
WALL_THICKNESS = 2.54
FILLET_RADIUS = 5.08

# The six source outline vertices translated by the outline bounding-box centre, in millimetres.
OUTLINE = [(56.46, -32.68), (-0.08, -65.24), (-56.53, -32.55), (-56.46, 32.69), (0.08, 65.24), (56.53, 32.55)]
shell = s3d.extrude("Hollow hexagonal shell", s3d.poly(OUTLINE), DEPTH + WALL_THICKNESS / 10)
shell = s3d.shell(shell, WALL_THICKNESS, open="top")
s3d.fillet(shell, FILLET_RADIUS, edges="top bottom")