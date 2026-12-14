import sand3d as s3d
import math
OUTER_SIZE = 100.0
THICKNESS = 10.0
HEIGHT = 30.0
RECESS_DEPTH = 5.0
CHAMFER_DIST = 0.5
INNER_SIZE_BOTTOM = OUTER_SIZE - 2 * THICKNESS
INNER_SIZE_TOP = INNER_SIZE_BOTTOM + 2 * RECESS_DEPTH
TAPER_ANGLE = math.degrees(math.atan((INNER_SIZE_TOP - INNER_SIZE_BOTTOM) / 2 / HEIGHT))
shell = s3d.extrude("ParametricShell", s3d.rect(OUTER_SIZE, OUTER_SIZE), HEIGHT)
cavity = s3d.extrude("cavity", s3d.rect(INNER_SIZE_BOTTOM, INNER_SIZE_BOTTOM), HEIGHT, taper=-TAPER_ANGLE)
s3d.cut(shell, cavity)
s3d.chamfer(shell, CHAMFER_DIST)