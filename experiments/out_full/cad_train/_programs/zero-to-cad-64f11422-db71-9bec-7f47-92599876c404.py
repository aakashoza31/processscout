import sand3d as s3d

HEIGHT = 80.0
BASE_RADIUS = 20.0
TOP_RADIUS = 30.0
WALL_THICKNESS = 2.0
BASE_HEIGHT = 10.0
FILLET_RADIUS = 0.5
SPIRAL_PITCH = 5.0
SPIRAL_TURNS = int((HEIGHT - BASE_HEIGHT) / SPIRAL_PITCH)
SPIRAL_CUT_WIDTH = 1.5
MOUNT_HOLE_DIA = 3.0
MOUNT_HOLE_SPACING = 25.0
MOUNT_HOLE_ROWS = 2

outer = s3d.cone("Lofted shell", 2 * BASE_RADIUS, BASE_HEIGHT, d2=2 * TOP_RADIUS)
inner = s3d.cone("inner loft", 2 * (BASE_RADIUS - WALL_THICKNESS), HEIGHT, d2=2 * (TOP_RADIUS - WALL_THICKNESS))
shell = s3d.cut(outer, inner)
s3d.chamfer(shell, FILLET_RADIUS, edges="top", angle=30)
hole_center_radius = TOP_RADIUS - WALL_THICKNESS - MOUNT_HOLE_DIA
hole_frames = s3d.grid(2, MOUNT_HOLE_ROWS, 2 * hole_center_radius, MOUNT_HOLE_SPACING).move(z=BASE_HEIGHT)
s3d.hole(shell, MOUNT_HOLE_DIA, depth=BASE_HEIGHT + 2 * WALL_THICKNESS, on=hole_frames)