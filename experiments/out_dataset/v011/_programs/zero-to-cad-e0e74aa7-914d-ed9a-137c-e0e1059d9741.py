import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
COVER_HEIGHT = 30.0
FLANGE_DIAMETER = 70.0
FLANGE_THICKNESS = 4.0
WALL_THICKNESS = 5.0
SENSOR_PORT_DIAMETER = 15.0
SENSOR_RECESS_DEPTH = 8.0
SENSOR_ANGLE = 30.0
INTERIOR_FILLET_RADIUS = 2.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 6.0
RIB_COUNT = 4

body = s3d.tube("Cover", OUTER_DIAMETER, OUTER_DIAMETER - 2 * WALL_THICKNESS, COVER_HEIGHT)
s3d.fillet(body, INTERIOR_FILLET_RADIUS, edges="bottom")
rib_radius = OUTER_DIAMETER / 2 - WALL_THICKNESS - RIB_WIDTH / 2
rib_z = FLANGE_THICKNESS + 5 - WALL_THICKNESS / 2
ribs = s3d.at(s3d.box("Internal rib", RIB_WIDTH, RIB_HEIGHT, WALL_THICKNESS), on=s3d.ring(RIB_COUNT, rib_radius), z=rib_z - WALL_THICKNESS / 2)
s3d.join(body, ribs)
sensor_offset_radius = OUTER_DIAMETER / 2 - WALL_THICKNESS - SENSOR_PORT_DIAMETER / 2 - 2
sensor_center_z = COVER_HEIGHT - SENSOR_RECESS_DEPTH / 2 - 5
sensor = s3d.at(s3d.cylinder("Sensor recess cutter", SENSOR_PORT_DIAMETER, SENSOR_RECESS_DEPTH), x=sensor_offset_radius, z=sensor_center_z, ry=SENSOR_ANGLE)
s3d.cut(body, sensor)