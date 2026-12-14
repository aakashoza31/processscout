import sand3d as s3d

OUTER_RADIUS = 30.0
HEIGHT = 20.0
WALL_THICKNESS = 3.0
POCKET_RADIUS = 12.0
POCKET_DEPTH = 8.0
LATTICE_SPACING = 8.0
LATTICE_DIA = 2.0
FILLET_SIZE = 1.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 20.0

base = s3d.cylinder("Base", 2 * OUTER_RADIUS, HEIGHT)
s3d.pocket(base, s3d.circle(2 * POCKET_RADIUS), depth=POCKET_DEPTH, on=base.face("top"))
s3d.fillet(base, FILLET_SIZE, edges="top")
s3d.hole(base, LATTICE_DIA, on=s3d.grid(7, 7, LATTICE_SPACING, LATTICE_SPACING).move(x=-3.0, y=-3.0))
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=(MOUNT_HOLE_OFFSET, 0))