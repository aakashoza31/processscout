import sand3d as s3d
import math

BODY_LENGTH = 80.0
OUTER_DIAMETER = 40.0
WALL_THICKNESS = 4.0
INLET_DIAMETER = 20.0
OUTLET_DIAMETER = 15.0
THREAD_PITCH = 3.0
THREAD_LENGTH = 20.0
THREAD_DEPTH = 1.5
RIB_THICKNESS = 2.0
RIB_HEIGHT = 12.0
RIB_COUNT = 6
RIB_DEPTH_Z = BODY_LENGTH * 0.6
CHAMFER_DISTANCE = 1.0

outer_radius = OUTER_DIAMETER / 2.0
inner_radius = outer_radius - WALL_THICKNESS
teeth_count = int((2 * math.pi * outer_radius) / THREAD_PITCH)

body = s3d.tube("Body", OUTER_DIAMETER, OUTER_DIAMETER - 2 * WALL_THICKNESS, BODY_LENGTH)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top", angle=30)
notch = s3d.box("Inlet notch", THREAD_DEPTH, THREAD_PITCH, THREAD_LENGTH + 2.0)
notches = s3d.at(notch, on=s3d.ring(teeth_count, outer_radius - THREAD_DEPTH / 2), z=-1)
s3d.cut(body, notches)
rib = s3d.box("Internal rib", RIB_HEIGHT + 0.01, RIB_THICKNESS, RIB_DEPTH_Z)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, inner_radius - RIB_HEIGHT / 2 + 0.01 / 2), z=BODY_LENGTH - RIB_DEPTH_Z / 2)
s3d.join(body, ribs)