import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
CAP_THICKNESS = 10.0
RIM_FILLET_RADIUS = 5.0
TAB_WIDTH = 6.0
TAB_HEIGHT = 20.0
TAB_THICKNESS = 2.0

cap = s3d.cylinder("Cap", OUTER_DIAMETER, CAP_THICKNESS)
s3d.fillet(cap, RIM_FILLET_RADIUS, edges="top")
tab = s3d.at(s3d.box("Mounting tab", TAB_WIDTH, TAB_HEIGHT, TAB_THICKNESS), x=OUTER_DIAMETER / 2 - TAB_WIDTH / 2, y=0, z=CAP_THICKNESS / 2 - TAB_THICKNESS / 2)
s3d.join(cap, tab)