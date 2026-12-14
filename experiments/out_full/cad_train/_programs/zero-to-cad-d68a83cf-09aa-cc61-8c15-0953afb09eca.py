import sand3d as s3d

WIDTH = 60.0
DEPTH = 40.0
HEIGHT = 20.0
WALL = 3.0
CHAMFER = 1.5
FILLET = 1.0
THREAD_DIA = 8.0
THREAD_DEPTH = 6.0
THREAD_CLEARANCE = 0.5
MOUNT_HOLE_DIA = 2.0
MOUNT_HOLE_OFFSET = 10.0

socket = s3d.box("Socket", WIDTH, DEPTH, HEIGHT)
s3d.at(socket, x=-WIDTH / 2, y=-DEPTH / 2)
cavity = s3d.box("Inner cavity cutter", WIDTH - WALL, DEPTH - WALL, HEIGHT - 2 * WALL)
s3d.at(cavity, x=-(WIDTH - 2 * WALL) / 2 + WALL / 2, y=-(DEPTH - 2 * WALL) / 2 + WALL / 2, z=WALL)
s3d.cut(socket, cavity)
s3d.hole(socket, THREAD_DIA, depth=THREAD_DEPTH + THREAD_CLEARANCE, on=(0, 0))
s3d.hole(socket, MOUNT_HOLE_DIA, on=[(-WIDTH / 2 + WALL + MOUNT_HOLE_OFFSET, -DEPTH / 2 + WALL), (WIDTH / 2 - WALL - MOUNT_HOLE_OFFSET, -DEPTH / 2 + WALL)])