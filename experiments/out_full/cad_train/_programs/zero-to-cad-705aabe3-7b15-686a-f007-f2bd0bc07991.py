import sand3d as s3d
import math

GEAR_DIAMETER = 80.0
GEAR_THICKNESS = 12.0
TOOTH_COUNT = 18
TOOTH_WIDTH = 5.0
TOOTH_DEPTH = 6.0
PITCH_RADIUS = GEAR_DIAMETER * 0.4
BASE_RADIUS = GEAR_DIAMETER / 2.0
HUB_DIAMETER = 30.0
HUB_THICKNESS = 12.0
BORE_DIAMETER = 10.0
KEY_SLOT_WIDTH = 4.0
KEY_SLOT_DEPTH = 8.0
CHAMFER_SIZE = 0.5

gear = s3d.cylinder("Gear", GEAR_DIAMETER, GEAR_THICKNESS)
hub = s3d.cylinder("Hub", HUB_DIAMETER, HUB_THICKNESS)
s3d.join(gear, hub)
teeth = s3d.at(
    s3d.box("Tooth", TOOTH_WIDTH, TOOTH_DEPTH, GEAR_THICKNESS),
    on=s3d.ring(TOOTH_COUNT, PITCH_RADIUS),
    z=GEAR_THICKNESS,
)
s3d.join(gear, teeth)
s3d.hole(gear, BORE_DIAMETER)
s3d.chamfer(gear, CHAMFER_SIZE, edges="side", angle=89.0)