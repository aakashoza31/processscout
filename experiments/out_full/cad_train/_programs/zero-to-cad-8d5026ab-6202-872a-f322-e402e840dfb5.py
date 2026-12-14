import sand3d as s3d
OUTER_WIDTH = 80.0
OUTER_DEPTH = 60.0
OUTER_HEIGHT = 30.0
WALL_THICKNESS = 4.0
FILLET_RADIUS = 3.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 5.0
hole_height = OUTER_WIDTH + 2 * WALL_THICKNESS
x_offset = OUTER_WIDTH / 2 - WALL_THICKNESS - MOUNT_HOLE_OFFSET
outer = s3d.extrude("Socket", s3d.rect(OUTER_WIDTH, OUTER_DEPTH, r=FILLET_RADIUS), OUTER_HEIGHT)
cavity = s3d.at(s3d.box("Cavity", OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_DEPTH - 2 * WALL_THICKNESS, OUTER_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(outer, cavity)
s3d.hole(outer, MOUNT_HOLE_DIAMETER, depth=2 * hole_height, on=[s3d.Frame((x_offset, 0, OUTER_HEIGHT / 2)).turn(ry=90), s3d.Frame((-x_offset, 0, OUTER_HEIGHT / 2)).turn(ry=90)])
outer = s3d.at(outer, z=OUTER_HEIGHT / 2)