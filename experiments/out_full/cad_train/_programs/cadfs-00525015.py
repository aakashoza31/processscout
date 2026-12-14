import sand3d as s3d
import math

PROFILE_HALF_HEIGHT = 22.5
WEB_WIDTH = 5.0
SHOULDER_WIDTH = 10.0
SHOULDER_HALF_HEIGHT = 9.5
LOWER_OUTER_Y = -6.5
EXTRUSION_LENGTH = 600.0
HOLE_RADIUS = 2.75
HOLE_OFFSET_ALONG_LENGTH = 30.0
HOLE_OFFSET_ACROSS_PROFILE = 15.0
HOLE_DEPTH = WEB_WIDTH

# Centred cross-section outline in millimetres; measured curved cheek points rounded to 0.01.
profile = s3d.poly([
    (-18.5, PROFILE_HALF_HEIGHT),
    (-13.5, PROFILE_HALF_HEIGHT),
    (-13.5, SHOULDER_HALF_HEIGHT),
    (-8.5, SHOULDER_HALF_HEIGHT),
    (-8.5, 6.38),
    (-0.61, 4.12),
    s3d.arc(through=(18.50, 0.04), to=(-0.58, -4.19)),
    (-8.5, LOWER_OUTER_Y),
    (-8.5, -SHOULDER_HALF_HEIGHT),
    (-13.5, -SHOULDER_HALF_HEIGHT),
    (-13.5, -PROFILE_HALF_HEIGHT),
    (-18.5, -PROFILE_HALF_HEIGHT),
])
rail = s3d.extrude("ParametricRail", profile, EXTRUSION_LENGTH)
# Hole stations: symmetric pairs at +/-30 mm from each end of the 600 mm extrusion;
# each station has a symmetric pair across the profile at +/-15 mm.
frames = [
    s3d.Frame((-16.0, -HOLE_OFFSET_ACROSS_PROFILE, 270.0), normal=(1, 0, 0)),
    s3d.Frame((-16.0, HOLE_OFFSET_ACROSS_PROFILE, 270.0), normal=(1, 0, 0)),
    s3d.Frame((-16.0, -HOLE_OFFSET_ACROSS_PROFILE, 330.0), normal=(1, 0, 0)),
    s3d.Frame((-16.0, HOLE_OFFSET_ACROSS_PROFILE, 330.0), normal=(1, 0, 0)),
]
s3d.hole(rail, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=frames)