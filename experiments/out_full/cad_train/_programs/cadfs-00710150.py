import sand3d as s3d

RIGHT_AXIAL = 8.0
LEFT_SHOULDER = -10.0
LEFT_RIM = -17.0
INNER_RADIUS = 5.5
SHOULDER_RADIUS = 12.0
RIM_RADIUS = 42.75
STEP_RADIUS = 38.75
UPPER_STEP_RADIUS = 39.75

# Rounded samples of the three shallow rim arcs in the axial-radius section.
profile = s3d.poly([
    (STEP_RADIUS, 0.0),
    (UPPER_STEP_RADIUS, 0.0),
    (41.87, -0.88),
    (RIM_RADIUS, -3.0),
    (RIM_RADIUS, -7.0),
    (RIM_RADIUS, -10.3),
    (RIM_RADIUS, -14.3),
    (42.29, -15.89),
    (41.06, LEFT_RIM),
    (SHOULDER_RADIUS, LEFT_RIM),
    (SHOULDER_RADIUS, LEFT_SHOULDER),
    (INNER_RADIUS, LEFT_SHOULDER),
    (INNER_RADIUS, RIGHT_AXIAL),
    (STEP_RADIUS, RIGHT_AXIAL),
])
part = s3d.revolve("RevolvedPart", profile)
part = s3d.transform(part, ry=90, x=4.5, z=RIM_RADIUS)