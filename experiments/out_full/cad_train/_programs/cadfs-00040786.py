import sand3d as s3d
OUTER_WIDTH = 40.64
OUTER_DEPTH = 40.64
HEIGHT = 44.45
WALL_THICKNESS = 1.27
CORNER_CHAMFER = 5.08

shell = s3d.extrude("ParametricShell", s3d.rect(OUTER_WIDTH, OUTER_DEPTH), HEIGHT)
opening = s3d.extrude("opening", s3d.poly([(-14.61, -19.05), (14.61, -19.05), (19.69, -13.97), (19.69, 13.97), (14.61, 19.05), (-14.61, 19.05), (-19.69, 13.97), (-19.69, -13.97)]), HEIGHT - WALL_THICKNESS)
s3d.at(opening, z=WALL_THICKNESS)
s3d.cut(shell, opening)