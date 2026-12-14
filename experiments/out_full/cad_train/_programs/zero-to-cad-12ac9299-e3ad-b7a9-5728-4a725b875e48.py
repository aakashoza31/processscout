import sand3d as s3d
import math

INLET_RADIUS = 30.0
OUTLET_RADIUS = 15.0
OUTLET_HEIGHT = 70.0
SHAFT_DIAMETER = 10.0
WALL_THICKNESS = 5.0
FILLET_RADIUS = 2.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 30.0
RIB_THICKNESS = WALL_THICKNESS
RIB_COUNT = 6

TAPER_ANGLE = math.degrees(math.atan((INLET_RADIUS - OUTLET_RADIUS) / OUTLET_HEIGHT))
INNER_RADIUS = INLET_RADIUS - WALL_THICKNESS

body = s3d.extrude("Body", s3d.circle(INLET_RADIUS * 2), OUTLET_HEIGHT, taper=TAPER_ANGLE)
s3d.chamfer(body, FILLET_RADIUS, edges="bottom", angle=math.degrees(0.15))
s3d.hole(body, SHAFT_DIAMETER)
ribs = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_THICKNESS), on=s3d.ring(RIB_COUNT, INNER_RADIUS))
body = s3d.join(body, ribs)