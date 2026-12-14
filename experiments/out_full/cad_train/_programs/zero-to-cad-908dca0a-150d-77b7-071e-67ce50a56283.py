import sand3d as s3d
import math
SLEEVE_LENGTH = 60.0
OUTER_DIAMETER = 30.0
INNER_DIAMETER = 20.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 4.0
RIB_SPACING_ANGLE = 30.0
FILLET_RADIUS = 2.0
RIB_OVERLAP = 0.5

sleeve = s3d.tube("Sleeve", OUTER_DIAMETER, INNER_DIAMETER, SLEEVE_LENGTH)
s3d.fillet(sleeve, FILLET_RADIUS, edges="top bottom")
ribs = s3d.at(s3d.box("Rib", RIB_HEIGHT, RIB_WIDTH, SLEEVE_LENGTH), on=s3d.ring(12, OUTER_DIAMETER / 2 + RIB_HEIGHT / 2 - RIB_OVERLAP))
s3d.join(sleeve, ribs)