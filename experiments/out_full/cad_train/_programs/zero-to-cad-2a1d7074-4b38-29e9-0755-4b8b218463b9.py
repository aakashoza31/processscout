import sand3d as s3d

CHANNEL_LEN = 100.0
CHANNEL_W = 40.0
CHANNEL_H = 30.0
WALL_T = 2.0
STEP_LEN1 = 40.0
STEP_LEN2 = 70.0
STEP_HEIGHT1 = 12.0
STEP_HEIGHT2 = 20.0
EXIT_FILLET_R = 5.0
LASER_ETCH_DEPTH = 0.5
LASER_ETCH_SPACING = 6.0
LASER_ETCH_WIDTH = 2.0

channel = s3d.box("Channel", CHANNEL_LEN, CHANNEL_W, CHANNEL_H)
s3d.fillet(channel, EXIT_FILLET_R, edges="top")
cavity = s3d.at(s3d.box("Cavity", CHANNEL_LEN - 2 * WALL_T, CHANNEL_W - 2 * WALL_T, CHANNEL_H - 2 * WALL_T), z=WALL_T)
s3d.cut(channel, cavity)
s3d.pocket(channel, s3d.rect(LASER_ETCH_WIDTH, LASER_ETCH_WIDTH), depth=LASER_ETCH_DEPTH, on=s3d.grid(7, 6, LASER_ETCH_SPACING, LASER_ETCH_SPACING).move(z=CHANNEL_H))