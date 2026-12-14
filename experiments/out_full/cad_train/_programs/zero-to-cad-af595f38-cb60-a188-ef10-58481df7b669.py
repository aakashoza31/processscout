import sand3d as s3d
import math
NUM_TEETH = 22
GEAR_THICKNESS = 10.0
WALL_THICKNESS = 4.0
HUB_RADIUS = 20.0
BORE_RADIUS = 6.0
TOOTH_HEIGHT = 8.0
CHAMFER_DISTANCE = 1.0
MOUNT_HOLE_DIAMETER = 4.0
KEYWAY_WIDTH = 4.0
KEYWAY_DEPTH = 3.0
ROOT_RADIUS = HUB_RADIUS + WALL_THICKNESS
TOOTH_WIDTH = 2 * math.pi * ROOT_RADIUS / NUM_TEETH * 0.7
MOUNT_HOLE_OFFSET = HUB_RADIUS * 0.6
body = s3d.cylinder("gear", ROOT_RADIUS * 2, GEAR_THICKNESS)
s3d.at(body, z=GEAR_THICKNESS / 2)
teeth = s3d.at(s3d.box("tooth", TOOTH_WIDTH, TOOTH_HEIGHT, GEAR_THICKNESS), on=s3d.ring(NUM_TEETH, ROOT_RADIUS + TOOTH_HEIGHT / 2, start=90), z=0)
s3d.join(body, teeth)
s3d.hole(body, BORE_RADIUS * 2)
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_HOLE_OFFSET * math.sqrt(2), start=45))
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top", angle=45)