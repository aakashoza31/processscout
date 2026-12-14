import sand3d as s3d
import math
OUTER_RADIUS = 30.0
INNER_RADIUS = 15.0
HEIGHT = 30.0
RIB_THICKNESS = 4.0
RIB_RADIAL_EXTENSION = 8.0
NUM_RIBS = 6
CHAMFER_SIZE = 2.0
MOUNT_HOLE_DIA = 4.0
MOUNT_SPACING = 12.0
SLOT_WIDTH = 6.0
SLOT_HEIGHT = 12.0

body = s3d.at(s3d.cylinder("Retainer", 2 * OUTER_RADIUS, HEIGHT), z=HEIGHT / 2)
rib = s3d.box("rib", RIB_RADIAL_EXTENSION, RIB_THICKNESS, HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(NUM_RIBS, INNER_RADIUS + RIB_RADIAL_EXTENSION / 2))
s3d.join(body, ribs)
hole_points = [(-MOUNT_SPACING, 0), (0, 0), (MOUNT_SPACING, 0), (-MOUNT_SPACING / 2, -MOUNT_SPACING * math.sqrt(3) / 2), (MOUNT_SPACING / 2, -MOUNT_SPACING * math.sqrt(3) / 2)]
s3d.hole(body, MOUNT_HOLE_DIA, on=[s3d.Frame((x, y, HEIGHT + HEIGHT / 2)) for x, y in hole_points])
s3d.chamfer(body, CHAMFER_SIZE, edges="top")