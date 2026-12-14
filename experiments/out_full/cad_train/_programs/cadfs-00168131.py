import sand3d as s3d

WIRE_RADIUS = 0.889
PATH_RADIUS = 47.244

# Source path endpoint coordinates and tangent vectors, rounded to 0.01 mm.
ARC_MID = (-45.63, 12.23)
ARC_END = (40.91, -23.62)
SPLINE1_START = (35.80, -13.03)
SPLINE1_END = ARC_END
SPLINE1_START_TANGENT = (25.06, -9.12)
SPLINE1_END_TANGENT = (-4.33, -7.50)
SPLINE2_START = (37.52, -6.62)
SPLINE2_END = (PATH_RADIUS, 0.0)
SPLINE2_START_TANGENT = (26.82, -4.73)
SPLINE2_END_TANGENT = (0.0, 13.43)

# The circular run is anticlockwise from +X through ARC_MID to ARC_END.
main_path = s3d.poly([
    s3d.arc(r=PATH_RADIUS, start=0, end=330),
    s3d.spline([SPLINE1_END, SPLINE1_START], tangents=((-SPLINE1_END_TANGENT[0], -SPLINE1_END_TANGENT[1]), (-SPLINE1_START_TANGENT[0], -SPLINE1_START_TANGENT[1])))
])
end_path = s3d.spline([SPLINE2_START, SPLINE2_END], tangents=(SPLINE2_START_TANGENT, SPLINE2_END_TANGENT))
main_wire = s3d.wire("MainSweep", main_path, 2 * WIRE_RADIUS)
end_wire = s3d.wire("EndSweep", end_path, 2 * WIRE_RADIUS)