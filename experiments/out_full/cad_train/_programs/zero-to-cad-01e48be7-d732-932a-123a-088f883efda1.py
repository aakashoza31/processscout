import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_DEPTH = 60.0
OUTER_HEIGHT = 40.0
WALL_THICKNESS = 3.0
RIB_THICKNESS = 5.0
RIB_HEIGHT = 15.0
RIB_SPACING = 20.0
SOCKET_RADIUS = 12.0
SOCKET_DEPTH = 25.0
MOUNT_HOLE_DIA = 5.0
EDGE_CHAMFER = 2.0

outer = s3d.extrude("Enclosure", s3d.rect(OUTER_WIDTH, OUTER_DEPTH, r=WALL_THICKNESS), OUTER_HEIGHT)
cavity = s3d.at(s3d.extrude("Cavity", s3d.rect(OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_DEPTH - 2 * WALL_THICKNESS, r=WALL_THICKNESS), OUTER_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(outer, cavity)
ribs = s3d.at(s3d.extrude("Internal rib", s3d.rect(RIB_THICKNESS, OUTER_DEPTH - 2 * WALL_THICKNESS, r=WALL_THICKNESS / 4), RIB_HEIGHT), on=s3d.grid(4, 1, RIB_SPACING), z=WALL_THICKNESS)
s3d.join(outer, ribs)
s3d.hole(outer, MOUNT_HOLE_DIA, depth=OUTER_WIDTH + 2 * WALL_THICKNESS, on=[s3d.Frame((0, 0, OUTER_HEIGHT / 4), (1, 0, 0)), s3d.Frame((0, 0, 3 * OUTER_HEIGHT / 4), (1, 0, 0))])
s3d.hole(outer, 2 * SOCKET_RADIUS, depth=SOCKET_DEPTH + WALL_THICKNESS, on=s3d.Frame((0, -OUTER_DEPTH / 2, OUTER_HEIGHT / 2), (0, -1, 0)))