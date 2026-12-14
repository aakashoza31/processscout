import sand3d as s3d
LENGTH = 2438.4
WIDTH = 1219.2
EXTRUDE_DEPTH = 107.95
EXTRUDE_OFFSET = 25.4
SHELL_THICKNESS = 76.2

shell = s3d.box("ShelledExtrusion", LENGTH, WIDTH, EXTRUDE_DEPTH)
cavity = s3d.box("cavity", LENGTH - 2 * SHELL_THICKNESS, WIDTH - 2 * SHELL_THICKNESS, EXTRUDE_DEPTH - SHELL_THICKNESS)
shell = s3d.cut(shell, s3d.at(cavity, z=0))