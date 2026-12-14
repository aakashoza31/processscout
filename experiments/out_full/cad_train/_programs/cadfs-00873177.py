import sand3d as s3d
import math

BASE_RADIUS = 12.5
EXTRUDE_DEPTH = 22.0
START_OFFSET = 25.0
DRAFT_ANGLE = 16.0
TOP_FILLET_RADIUS = 6.0
WALL_THICKNESS = 1.5

TOP_RADIUS = BASE_RADIUS - EXTRUDE_DEPTH * math.tan(math.radians(DRAFT_ANGLE))

shell = s3d.extrude("DraftedShell", s3d.circle(BASE_RADIUS * 2), EXTRUDE_DEPTH, taper=DRAFT_ANGLE)
shell = s3d.at(shell, z=START_OFFSET)
shell = s3d.fillet(shell, TOP_FILLET_RADIUS, edges="top")
shell = s3d.shell(shell, WALL_THICKNESS, open="bottom")
shell = s3d.at(shell, z=-START_OFFSET)