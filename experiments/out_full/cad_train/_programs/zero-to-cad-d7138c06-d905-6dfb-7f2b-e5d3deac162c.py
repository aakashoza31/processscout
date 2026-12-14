import sand3d as s3d
import math

OUTER_FLAT_TO_FLAT = 80.0
HEIGHT = 30.0
WALL_THICKNESS = 4.0
CHAMFER_DISTANCE = 1.0
SOCKET_DEPTH = 12.0
SOCKET_FLAT_TO_FLAT = 40.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_RADIUS = 30.0

outer_diameter = OUTER_FLAT_TO_FLAT / math.cos(math.pi / 6)
inner_flat_to_flat = OUTER_FLAT_TO_FLAT - 2 * WALL_THICKNESS
inner_diameter = inner_flat_to_flat / math.cos(math.pi / 6)
inner_socket_diameter = SOCKET_FLAT_TO_FLAT / math.cos(math.pi / 6)

body = s3d.extrude("Hex shell", s3d.polygon(6, outer_diameter), HEIGHT)
cavity = s3d.at(s3d.extrude("Cavity", s3d.polygon(6, inner_diameter), HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
body = s3d.cut(body, cavity)
s3d.hole(body, MOUNT_HOLE_DIAMETER, depth=HEIGHT + 2 * WALL_THICKNESS, on=s3d.ring(6, MOUNT_HOLE_RADIUS))
boss = s3d.at(s3d.extrude("Socket boss", s3d.polygon(6, inner_socket_diameter), SOCKET_DEPTH), z=HEIGHT)
body = s3d.join(body, boss)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top bottom")