import sand3d as s3d

LEFT_CENTER_X = -520.7
LEFT_RADIUS = 85.725
RIGHT_CENTER_X = 379.4125
RIGHT_RADIUS = 141.2875
TRANSITION_X = 47.625
PLATE_Z = 25.4
PLATE_DEPTH = 19.05

X_OFFSET = (LEFT_RADIUS - RIGHT_CENTER_X - RIGHT_RADIUS - LEFT_CENTER_X) / 2

# Outline coordinates are translated by X_OFFSET to centre the source bounds.
plate = s3d.extrude("ParametricPlate", s3d.poly([
    (LEFT_CENTER_X + X_OFFSET, LEFT_RADIUS),
    s3d.arc(center=(LEFT_CENTER_X + X_OFFSET, 0), r=LEFT_RADIUS, start=90, end=270),
    (RIGHT_CENTER_X + X_OFFSET, -RIGHT_RADIUS),
    s3d.arc(center=(RIGHT_CENTER_X + X_OFFSET, 0), r=RIGHT_RADIUS, start=-90, end=90),
    (TRANSITION_X + X_OFFSET, RIGHT_RADIUS),
    (RIGHT_CENTER_X + X_OFFSET, RIGHT_RADIUS),
]), PLATE_DEPTH)