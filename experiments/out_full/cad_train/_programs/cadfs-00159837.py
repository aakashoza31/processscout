import sand3d as s3d

# Three-point arc sketch coordinates in millimetres, rounded to 0.01.
INNER_START = (-9.27, 9.81)
INNER_MID = (8.90, -10.15)
INNER_END = (-8.52, 10.47)
OUTER_START = (-11.91, 12.82)
OUTER_MID = (11.54, -13.15)
OUTER_END = (-11.16, 13.48)
EXTRUSION_DEPTH = 17

profile = s3d.poly([
    INNER_START,
    s3d.arc(through=INNER_MID, to=INNER_END),
    OUTER_END,
    s3d.arc(through=OUTER_MID, to=OUTER_START),
])
part = s3d.extrude("Extruded_Arc_Profile", profile, EXTRUSION_DEPTH)