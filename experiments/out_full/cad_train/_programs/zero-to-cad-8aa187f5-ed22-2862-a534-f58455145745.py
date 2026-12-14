import sand3d as s3d
import math

JAW_LENGTH = 80.0
JAW_WIDTH = 30.0
JAW_THICKNESS = 12.0
TAPER_ANGLE_DEG = 5.0
BASE_FILLET_RADIUS = 2.0
PIN_HOLE_DIAMETER = 8.0
RELIEF_WIDTH = 12.0
RELIEF_LENGTH = 20.0
RELIEF_DEPTH = 4.0
RIB_HEIGHT = 6.0
RIB_WIDTH = 10.0
RIB_SPACING = 15.0

TOP_HALF_WIDTH = (JAW_WIDTH - 2 * JAW_LENGTH * math.tan(math.radians(TAPER_ANGLE_DEG))) / 2
jaw = s3d.extrude("Jaw", s3d.poly([(-JAW_WIDTH / 2, 0), (-TOP_HALF_WIDTH, JAW_LENGTH), (TOP_HALF_WIDTH, JAW_LENGTH), (JAW_WIDTH / 2, 0)]), JAW_THICKNESS)
s3d.fillet(jaw, BASE_FILLET_RADIUS, edges="side")
s3d.hole(jaw, PIN_HOLE_DIAMETER, on=(0, 0))
s3d.pocket(jaw, s3d.rect(RELIEF_WIDTH, RELIEF_LENGTH), depth=JAW_THICKNESS - RELIEF_DEPTH / 2, on=jaw.face("top"))
s3d.pocket(jaw, s3d.rect(RIB_WIDTH, RIB_HEIGHT), depth=JAW_THICKNESS / 2, on=jaw.face("bottom").move(y=-JAW_LENGTH / 2))