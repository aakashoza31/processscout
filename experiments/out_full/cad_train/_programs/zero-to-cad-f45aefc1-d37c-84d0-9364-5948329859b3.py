import sand3d as s3d

OUTER_WIDTH = 60.0
OUTER_HEIGHT = 30.0
OUTER_THICKNESS = 10.0
WALL_THICKNESS = 3.0
BOSS_DIAMETER = 48.0
BOSS_HEIGHT = 6.0
FILLET_RADIUS = 0.8
HOLE_DIAMETER = 2.0
HOLE_OFFSET_Y = 8.0
HOLE_OFFSET_Z = 2.0

body = s3d.box("Part", OUTER_WIDTH, OUTER_HEIGHT, OUTER_THICKNESS)
s3d.cut(body, s3d.box("cavity", OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_HEIGHT - 2 * WALL_THICKNESS, OUTER_THICKNESS + 2 * WALL_THICKNESS))
boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.join(body, boss)
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(1, 2, 0, 2 * HOLE_OFFSET_Y).move(z=HOLE_OFFSET_Z))
# The side drills pass through the full width, at each of the two y positions.
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(1, 2, 0, 2 * HOLE_OFFSET_Y).move(z=HOLE_OFFSET_Z).turn(ry=90))
s3d.fillet(body, FILLET_RADIUS, edges="side")