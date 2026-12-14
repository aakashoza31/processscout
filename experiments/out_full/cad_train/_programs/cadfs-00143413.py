import sand3d as s3d

PLATE_WIDTH = 100.0
PLATE_HEIGHT = 175.0
PLATE_THICKNESS = 6.0
CORNER_RADIUS = 5.0
MOUNT_X = 43.0
MOUNT_Y = 80.5
MOUNT_RADIUS = 2.55
SMALL_HOLE_RADIUS = 0.5
HOLE_DEPTH = PLATE_THICKNESS + 2.0
ARC_SEGMENTS = 16

# The original perforation motif centers, grouped by their rows and branches (mm).
SMALL_HOLES_LOW = [(0.0, -67.0), (0.0, -65.0), (0.0, -63.0), (0.0, -61.0), (0.0, -59.0), (-1.90, -66.38), (-1.18, -68.62), (1.18, -68.62), (1.90, -66.38)]
SMALL_HOLES_UPPER_LEFT = [(-2.16, -63.63), (-3.24, -61.95), (-4.33, -60.27), (-3.64, -65.34), (-5.46, -64.51), (-7.28, -63.68), (-3.96, -67.57), (-5.94, -67.85), (-7.92, -68.14)]
SMALL_HOLES_LOWER_LEFT = [(-3.02, -69.62), (-4.53, -70.93), (-6.05, -72.24), (-1.13, -70.84), (-1.69, -72.76), (-2.25, -74.68)]
SMALL_HOLES_LOWER_RIGHT = [(1.13, -70.84), (1.69, -72.76), (2.25, -74.68), (3.02, -69.62), (4.53, -70.93), (6.05, -72.24)]
SMALL_HOLES_UPPER_RIGHT = [(3.96, -67.57), (5.94, -67.85), (7.92, -68.14), (3.64, -65.34), (5.46, -64.51), (7.28, -63.68), (2.16, -63.63), (3.24, -61.95), (4.33, -60.27)]

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=CORNER_RADIUS), PLATE_THICKNESS)
s3d.hole(plate, MOUNT_RADIUS * 2, on=s3d.grid(2, 2, 2 * MOUNT_X, 2 * MOUNT_Y))
s3d.hole(plate, SMALL_HOLE_RADIUS * 2, on=SMALL_HOLES_LOW + SMALL_HOLES_UPPER_LEFT + SMALL_HOLES_LOWER_LEFT + SMALL_HOLES_LOWER_RIGHT + SMALL_HOLES_UPPER_RIGHT)