import sand3d as s3d
TRAY_LENGTH = 90.0
TRAY_WIDTH = 80.0
TRAY_HEIGHT = 20.0
WALL_THICKNESS = 2.0
CHANNEL_WIDTH = 30.0
CHANNEL_DEPTH = 10.0
CHANNEL_SLOPE_ANGLE = 15.0
NOTCH_RADIUS = 3.0
SENSOR_HOLE_DIAMETER = 6.0
SENSOR_HOLE_DEPTH = 12.0
CHAMFER_SIZE = 1.0
FILLET_RADIUS = 1.5
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 10.0
tray = s3d.box("Tray", TRAY_LENGTH, TRAY_WIDTH, TRAY_HEIGHT)
cavity = s3d.at(s3d.extrude("Interior cavity", s3d.rect(TRAY_LENGTH - 2 * WALL_THICKNESS, TRAY_WIDTH - 2 * WALL_THICKNESS), TRAY_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(tray, cavity)
s3d.chamfer(tray, CHAMFER_SIZE, edges="side", angle=45)
channel = s3d.extrude("Channel rectangle", s3d.rect(CHANNEL_WIDTH, CHANNEL_DEPTH), TRAY_LENGTH + TRAY_HEIGHT, both=True)
notch = s3d.at(s3d.extrude("Channel notch", s3d.circle(2 * NOTCH_RADIUS), TRAY_LENGTH + TRAY_HEIGHT, both=True), y=-CHANNEL_DEPTH / 4)
s3d.join(channel, notch)
channel = s3d.at(channel, z=WALL_THICKNESS + CHANNEL_DEPTH / 2 + (TRAY_LENGTH + TRAY_HEIGHT) / 2, ry=CHANNEL_SLOPE_ANGLE)
s3d.cut(tray, channel)
s3d.hole(tray, SENSOR_HOLE_DIAMETER, depth=SENSOR_HOLE_DEPTH, on=s3d.Frame((0, 0, TRAY_HEIGHT)))
s3d.hole(tray, MOUNT_HOLE_DIAMETER, depth=WALL_THICKNESS, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET, 2 * MOUNT_HOLE_OFFSET).move(z=TRAY_HEIGHT))