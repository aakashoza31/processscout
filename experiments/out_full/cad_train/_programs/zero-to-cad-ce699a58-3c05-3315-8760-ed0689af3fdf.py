import sand3d as s3d
import math

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 10.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_OFFSET_X = 30.0
MOUNT_HOLE_OFFSET_Y = 20.0
HUB_DIAMETER = 30.0
HUB_HEIGHT = 15.0
GEAR_BASE_DIAMETER = 70.0
TAPER_ANGLE = 30.0
GEAR_CONE_HEIGHT = 20.0
NUM_TEETH = 20
TOOTH_WIDTH = 3.0
TOOTH_DEPTH = 6.0
TOOTH_HEIGHT = GEAR_CONE_HEIGHT + HUB_HEIGHT
EDGE_FILLET = 1.0

plate = s3d.box("Parametric assembly", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.fillet(plate, EDGE_FILLET, edges="side")
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET_X, 2 * MOUNT_HOLE_OFFSET_Y))
hub = s3d.at(s3d.cylinder("Hub", HUB_DIAMETER, HUB_HEIGHT), z=PLATE_THICKNESS)
cone_top_diameter = GEAR_BASE_DIAMETER - 2 * GEAR_CONE_HEIGHT * math.tan(math.radians(TAPER_ANGLE))
cone = s3d.at(s3d.cone("Tapered gear", GEAR_BASE_DIAMETER, GEAR_CONE_HEIGHT, d2=cone_top_diameter), z=PLATE_THICKNESS + HUB_HEIGHT)
s3d.join(plate, hub, cone)
tooth_radius = GEAR_BASE_DIAMETER / 2 - TOOTH_DEPTH / 2
tooth = s3d.box("Tooth cutter", TOOTH_WIDTH, TOOTH_DEPTH, TOOTH_HEIGHT)
teeth = s3d.at(tooth, on=s3d.ring(NUM_TEETH, tooth_radius))
s3d.cut(plate, teeth)