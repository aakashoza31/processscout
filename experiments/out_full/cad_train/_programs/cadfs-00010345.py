import sand3d as s3d

OUTER_RADIUS = 75.0
END_HALF_WIDTH = 28.98
END_HEIGHT = 50.0
TOP_SAGITTA = 51.2
WALL_THICKNESS = 3.0
BASE_RADIUS_OFFSET = 0.0
TOP_RADIUS_OFFSET = 16.08
HEIGHT = 60.0

wall = s3d.extrude("wall", s3d.superellipse(OUTER_RADIUS * 2 + WALL_THICKNESS * 2, (TOP_SAGITTA * 2) + WALL_THICKNESS * 2, n=2.4), HEIGHT, taper=-15)
wall = s3d.shell(wall, WALL_THICKNESS, open="top bottom")