import sand3d as s3d
import math

X_LEFT = -58.2
X_RIGHT = 40.5
Y_BOTTOM = 42.15
Y_TOP = 28.94
AXIS_X0 = -65.11
AXIS_Y0 = -39.95
AXIS_X1 = 63.91
AXIS_Y1 = 7.5

AXIS_DX = AXIS_X1 - AXIS_X0
AXIS_DY = AXIS_Y1 - AXIS_Y0
AXIS_LENGTH = math.sqrt(AXIS_DX * AXIS_DX + AXIS_DY * AXIS_DY)
AXIS_UX = AXIS_DX / AXIS_LENGTH
AXIS_UY = AXIS_DY / AXIS_LENGTH
PERP_X = -AXIS_UY
PERP_Y = AXIS_UX
AXIS_ANGLE = math.degrees(math.atan2(AXIS_UY, AXIS_UX))

PROFILE = [(X_LEFT, Y_BOTTOM), (X_RIGHT, Y_BOTTOM), (X_RIGHT, Y_TOP), (X_LEFT, Y_TOP)]
PROFILE_AXIS = [((x - AXIS_X0) * AXIS_UX + (y - AXIS_Y0) * AXIS_UY, (x - AXIS_X0) * PERP_X + (y - AXIS_Y0) * PERP_Y) for x, y in PROFILE]
REVOLVE_PROFILE = [(radius, axial) for axial, radius in PROFILE_AXIS]

revolved = s3d.revolve("RevolvedProfile", REVOLVE_PROFILE)
s3d.transform(revolved, x=AXIS_X0, y=AXIS_Y0, ry=90, rz=AXIS_ANGLE)