import sand3d as s3d
import math

RADIUS = 5.75
CHORD_Y = -4.2
EXTRUSION_DEPTH = 30
OFFSET_DISTANCE = 25

CHORD_X = math.sqrt(RADIUS ** 2 - CHORD_Y ** 2)
CHORD_ANGLE = math.degrees(math.atan2(-CHORD_Y, CHORD_X))
profile = s3d.poly([
    s3d.arc(center=(0, 0), r=RADIUS, start=-CHORD_ANGLE, end=180 + CHORD_ANGLE),
    (-CHORD_X, CHORD_Y),
])
solid = s3d.extrude("Extruded_Profile", profile, EXTRUSION_DEPTH)