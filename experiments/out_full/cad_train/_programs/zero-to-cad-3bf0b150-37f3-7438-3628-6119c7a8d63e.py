import sand3d as s3d

LENGTH = 80.0
WIDTH = 50.0
HEIGHT = 60.0
WALL = 4.0
CHANNEL_D = 6.0
INLET_D = 8.0
MOUNT_D = 5.0
MOUNT_OFFSET = 10.0
CORNER = 1.0
TURNS = 4

RADIUS = WIDTH / 2 - WALL - CHANNEL_D / 2 - 1.0
PITCH = HEIGHT / TURNS

core = s3d.extrude("MoldCore", s3d.rect(LENGTH, WIDTH, chamfer=CORNER), HEIGHT)
channel_path = s3d.helix(RADIUS * 2, PITCH, HEIGHT)
channel = s3d.wire("HelixCutter", channel_path, CHANNEL_D)
s3d.cut(core, channel)
s3d.hole(core, INLET_D, on=[(RADIUS, 0)])
px = LENGTH / 2 - MOUNT_OFFSET - MOUNT_D / 2
py = WIDTH / 2 - MOUNT_OFFSET - MOUNT_D / 2
s3d.hole(core, MOUNT_D, on=s3d.grid(2, 2, 2 * px, 2 * py))