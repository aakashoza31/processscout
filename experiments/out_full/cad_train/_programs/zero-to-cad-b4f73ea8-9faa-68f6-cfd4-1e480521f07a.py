import sand3d as s3d

SOCKET_WIDTH = 60
SOCKET_DEPTH = 40
SOCKET_HEIGHT = 30
WALL_THICKNESS = 4
SEAT_HEIGHT = 12
SEAT_BOTTOM_RADIUS = 20
SEAT_TOP_RADIUS = 12
FILLET_RADIUS = 8
HOLE_DIAMETER = 6
HOLE_OFFSET = 10

shell = s3d.extrude("Shell", s3d.rect(SOCKET_WIDTH, SOCKET_DEPTH), SOCKET_HEIGHT)
inner = s3d.at(s3d.extrude("Inner cutter", s3d.rect(SOCKET_WIDTH - 2 * WALL_THICKNESS, SOCKET_DEPTH - 2 * WALL_THICKNESS), SOCKET_HEIGHT + 2 * WALL_THICKNESS), z=-WALL_THICKNESS)
s3d.cut(shell, inner)
seat_cone = s3d.cone("Seat cone", SEAT_HEIGHT * 2, SEAT_TOP_RADIUS, d2=SEAT_BOTTOM_RADIUS * 2)
seat_sphere = s3d.at(s3d.sphere("Seat sphere", FILLET_RADIUS * 2), z=SEAT_HEIGHT - FILLET_RADIUS)
seat = s3d.join(seat_cone, seat_sphere)
s3d.cut(shell, seat)