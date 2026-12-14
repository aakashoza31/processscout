import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_DEPTH = 60.0
HEIGHT = 30.0
WALL_THICKNESS = 4.0
TAB_WIDTH = 20.0
TAB_DEPTH = 30.0
CAVITY_WIDTH = OUTER_WIDTH - 2 * WALL_THICKNESS
CAVITY_HEIGHT = OUTER_DEPTH - 2 * WALL_THICKNESS - 10.0
CAVITY_DEPTH = 15.0
CENTRAL_HOLE_DIA = 15.0
INNER_FILLET = 2.0
OUTER_CHAMFER = 1.0
MOUNT_HOLE_DIA = 5.0

body = s3d.extrude("Enclosure", s3d.poly([(-40, -30), (40, -30), (40, 30), (10, 30), (10, 60), (-10, 60), (-10, 30), (-40, 30)], fillet=INNER_FILLET), HEIGHT)
s3d.hole(body, CENTRAL_HOLE_DIA)
s3d.hole(body, MOUNT_HOLE_DIA, depth=TAB_DEPTH + 2, on=[s3d.Frame((0, 60, 7.5), normal=(0, -1, 0)), s3d.Frame((0, 60, 22.5), normal=(0, -1, 0))])