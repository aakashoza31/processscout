import sand3d as s3d
import math

X_LEFT = -102.6
X_RIGHT = 42.36
Z_BOTTOM = 25.0
Z_TOP = 106.0
Y_FRONT = -64.78
Y_BACK = -7.08
FILLET_RADIUS = 142.44

DX = X_RIGHT - X_LEFT
DZ = Z_TOP - Z_BOTTOM
CHORD = math.sqrt(DX * DX + DZ * DZ)
SAGITTA = math.sqrt(FILLET_RADIUS * FILLET_RADIUS - (CHORD / 2) ** 2)
CENTER_X = (X_LEFT + X_RIGHT) / 2 - DZ / CHORD * SAGITTA
CENTER_Z = (Z_BOTTOM + Z_TOP) / 2 + DX / CHORD * SAGITTA
START = math.degrees(math.atan2(Z_BOTTOM - CENTER_Z, X_LEFT - CENTER_X))
END = math.degrees(math.atan2(Z_TOP - CENTER_Z, X_RIGHT - CENTER_X))
if END < START:
    END += 360

THICKNESS = Y_BACK - Y_FRONT
profile = s3d.poly([
    (X_RIGHT, Z_BOTTOM),
    (X_LEFT, Z_BOTTOM),
    s3d.arc(center=(CENTER_X, CENTER_Z), r=FILLET_RADIUS, start=START, end=END),
])
plate = s3d.extrude("FilletedExtrusion", profile, THICKNESS)
s3d.at(plate, x=-(X_LEFT + X_RIGHT) / 2, y=THICKNESS / 2, z=-Z_BOTTOM, rx=90)
