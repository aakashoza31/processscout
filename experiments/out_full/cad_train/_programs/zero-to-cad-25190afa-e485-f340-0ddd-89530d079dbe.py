import sand3d as s3d

SOCKET_WIDTH = 80.0
SOCKET_DEPTH = 60.0
SOCKET_HEIGHT = 20.0
WALL_THICKNESS = 5.0
CUTOUT_WIDTH = 40.0
CUTOUT_DEPTH = 30.0
FILLET_RADIUS = 3.0
CHAMFER_DISTANCE = 1.0
MOUNT_HOLE_DIA = 5.0
HOLE_OFFSET_X = 20.0
HOLE_OFFSET_Y = 15.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 12.0
RIB_SPACING = 10.0

body = s3d.extrude("Socket", s3d.poly([(-39, -30), (39, -30), (40, -29), (40, 29), (39, 30), (-39, 30), (-40, 29), (-40, -29)]), SOCKET_HEIGHT)
inner_width = SOCKET_WIDTH - 2 * WALL_THICKNESS
inner_depth = SOCKET_DEPTH - 2 * WALL_THICKNESS
inner = s3d.at(s3d.box("InnerPocket", inner_width, inner_depth, SOCKET_HEIGHT - WALL_THICKNESS), x=-inner_width / 2, y=-inner_depth / 2, z=-2)
body = s3d.cut(body, inner)
s3d.hole(body, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, 2 * HOLE_OFFSET_X, 2 * HOLE_OFFSET_Y))
rib_count = int((SOCKET_DEPTH - 2 * WALL_THICKNESS - 2 * RIB_SPACING) / (RIB_WIDTH + RIB_SPACING))
rib_length = SOCKET_WIDTH - 2 * WALL_THICKNESS
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, rib_length, RIB_HEIGHT), on=s3d.grid(1, rib_count, 0, RIB_WIDTH + RIB_SPACING).move(y=19), x=RIB_WIDTH / 2)
s3d.join(body, ribs)