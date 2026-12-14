import sand3d as s3d
import math

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 40.0
BLOCK_HEIGHT = 30.0
CHANNEL_WIDTH = 12.0
CHANNEL_HEIGHT = 8.0
STRAIGHT_SECTION = 30.0
BEND_LENGTH = 20.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 12.0
CHAMFER_DISTANCE = 0.5

part = s3d.box("Part", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
start_x = -BLOCK_LENGTH / 2 + 5.0
start_z = BLOCK_HEIGHT / 2
angle = 45
end_x = start_x + STRAIGHT_SECTION + BEND_LENGTH * math.cos(math.radians(angle))
end_z = start_z + BEND_LENGTH * math.sin(math.radians(angle))
straight = s3d.box("straight cutter", CHANNEL_WIDTH, CHANNEL_HEIGHT, STRAIGHT_SECTION + 2 * CHAMFER_DISTANCE)
straight = s3d.at(straight, x=start_x + STRAIGHT_SECTION / 2, y=0, z=start_z, ry=90)
angled = s3d.box("angled cutter", CHANNEL_WIDTH, CHANNEL_HEIGHT, BEND_LENGTH + 2 * CHAMFER_DISTANCE)
angled = s3d.at(angled, x=start_x + STRAIGHT_SECTION + BEND_LENGTH * math.cos(math.radians(angle)) / 2, y=0, z=start_z + BEND_LENGTH * math.sin(math.radians(angle)) / 2, ry=45)
s3d.cut(part, straight, angled)
s3d.chamfer(part, CHAMFER_DISTANCE, angle=30)