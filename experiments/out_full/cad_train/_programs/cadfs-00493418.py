import sand3d as s3d

HALF_LENGTH = 57.575
HEIGHT = 21.0
EXTRUSION_DEPTH = 5.4
WALL_THICKNESS = 2.54

length = 2 * HALF_LENGTH
cavity_length = length - 2 * WALL_THICKNESS
cavity_height = HEIGHT - 2 * WALL_THICKNESS

shell = s3d.box("ShelledExtrusion", length, HEIGHT, EXTRUSION_DEPTH)
s3d.pocket(shell, s3d.rect(cavity_length, cavity_height), depth=EXTRUSION_DEPTH - WALL_THICKNESS, on=shell.face("top"))
s3d.at(shell, z=0)