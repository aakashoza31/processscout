import sand3d as s3d
import math

X_LEFT_TOP = 103.63
Y_LEFT_TOP = 912.55
X_RIGHT_BOTTOM = 419.1
X_RIGHT_TOP = 306.83
Y_RIGHT_TOP = 914.4
THICKNESS = 19.05
CHAMFER_WIDTH = 19.05
CHAMFER_ANGLE = 7.0
CHAMFER_DROP = CHAMFER_WIDTH * math.tan(math.radians(CHAMFER_ANGLE))
NOTCH_LEFT = 76.2
NOTCH_RIGHT = 342.9
NOTCH_MID_X = 209.55
NOTCH_MID_Y = 49.88

profile = s3d.poly([
    (X_LEFT_TOP, Y_LEFT_TOP),
    (0, 0),
    s3d.arc(center=(NOTCH_MID_X, (NOTCH_MID_Y**2 - ((NOTCH_RIGHT-NOTCH_LEFT)/2)**2)/(2*NOTCH_MID_Y)), r=math.sqrt(((NOTCH_RIGHT-NOTCH_LEFT)/2)**2 + ((NOTCH_MID_Y**2 - ((NOTCH_RIGHT-NOTCH_LEFT)/2)**2)/(2*NOTCH_MID_Y))**2), start=math.degrees(math.atan2(-((NOTCH_MID_Y**2 - ((NOTCH_RIGHT-NOTCH_LEFT)/2)**2)/(2*NOTCH_MID_Y)), NOTCH_LEFT-NOTCH_MID_X)), end=math.degrees(math.atan2(-((NOTCH_MID_Y**2 - ((NOTCH_RIGHT-NOTCH_LEFT)/2)**2)/(2*NOTCH_MID_Y)), NOTCH_RIGHT-NOTCH_MID_X)) + 360),
    (X_RIGHT_BOTTOM, 0),
    (X_RIGHT_TOP, Y_RIGHT_TOP),
])
part = s3d.extrude("ParametricSolid", profile, THICKNESS)
s3d.chamfer(part, CHAMFER_WIDTH, edges="side", angle=CHAMFER_ANGLE)