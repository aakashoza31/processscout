import sand3d as s3d
import math

TEETH = 30
MODULE = 2.0
PRESSURE_ANGLE_DEG = 20.0
GEAR_THICKNESS = 10.0
BORE_DIAMETER = 10.0
CHAMFER_SIZE = 0.3
KEY_WIDTH = 5.0
KEY_HEIGHT = 3.0
HUB_HEIGHT = 2.0
HUB_EXTRA_RADIUS = 1.0
POCKET_WIDTH = 3.0
POCKET_LENGTH = 5.0
POCKET_DEPTH = 1.0

pitch_radius = MODULE * TEETH / 2
outer_radius = pitch_radius + MODULE
root_radius = pitch_radius - 1.25 * MODULE
gear = s3d.gear("Gear", TEETH, MODULE, GEAR_THICKNESS, bore=BORE_DIAMETER, angle=PRESSURE_ANGLE_DEG)
s3d.chamfer(gear, CHAMFER_SIZE, edges="side", angle=None)
key_x = root_radius + (outer_radius - root_radius) / 2
key = s3d.at(s3d.box("Key cutter", KEY_WIDTH, KEY_HEIGHT, GEAR_THICKNESS / 2), x=key_x, z=GEAR_THICKNESS / 2)
s3d.cut(gear, key)
hub = s3d.at(s3d.cylinder("Hub", BORE_DIAMETER + 2 * HUB_EXTRA_RADIUS, HUB_HEIGHT), z=GEAR_THICKNESS)
s3d.join(gear, hub)
pocket_x = outer_radius - POCKET_LENGTH / 2 - 2
pocket = s3d.at(s3d.box("Pocket cutter", POCKET_WIDTH, POCKET_LENGTH, POCKET_DEPTH), x=pocket_x, z=GEAR_THICKNESS - POCKET_DEPTH)
s3d.cut(gear, pocket)