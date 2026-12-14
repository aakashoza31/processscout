import sand3d as s3d
import math

OUTER_RADIUS = 30
VALVE_LENGTH = 60
WALL_THICKNESS = 5
RIB_WIDTH = 8
RIB_THICKNESS = 4
FILLET_RADIUS = 0.5
SPRING_HOLE_DIAMETER = 10
SPRING_HOLE_DEPTH = 20
MOUNT_TAB_WIDTH = 15
MOUNT_TAB_HEIGHT = 8
MOUNT_TAB_THICKNESS = 5
INLET_RECT_WIDTH = OUTER_RADIUS * 0.6
INLET_RECT_HEIGHT = OUTER_RADIUS * 0.4

body = s3d.cylinder("Valve body", OUTER_RADIUS * 2, VALVE_LENGTH)
cavity = s3d.at(s3d.cylinder("Internal cavity", (OUTER_RADIUS - WALL_THICKNESS) * 2, VALVE_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
rib = s3d.at(s3d.box("Internal rib", RIB_WIDTH, RIB_THICKNESS, VALVE_LENGTH))
s3d.join(body, rib)
s3d.hole(body, SPRING_HOLE_DIAMETER, depth=SPRING_HOLE_DEPTH, on=body.face("top"))
s3d.fillet(body, FILLET_RADIUS, edges="all")