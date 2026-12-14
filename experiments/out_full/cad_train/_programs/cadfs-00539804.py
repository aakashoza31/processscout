import sand3d as s3d

BOTTOM_AXIS_HEIGHT = 6.0
INNER_BOTTOM_HEIGHT = 9.0
INNER_BOTTOM_RADIUS = 27.0
LOWER_OUTER_RADIUS = 29.94
LOWER_TRANSITION_RADIUS = 26.94
OUTER_LIP_RADIUS = 40.5
TOP_HEIGHT = 96.0

# Rounded radial-height sketch coordinates; each tuple is a measured (radius, height) station.
RADIAL_SECTION = s3d.poly([
    (0.0, BOTTOM_AXIS_HEIGHT),
    (18.96, 6.0),
    s3d.arc(through=(23.24, 4.77), to=(26.22, 1.47)),
    (LOWER_TRANSITION_RADIUS, 0.0),
    (LOWER_OUTER_RADIUS, 0.0),
    (37.42, 12.96),
    s3d.arc(through=(38.22, 14.91), to=(38.5, 17.0)),
    (38.5, 18.0),
    (OUTER_LIP_RADIUS, 18.0),
    (32.44, 94.71),
    s3d.arc(through=(31.96, 95.58), to=(31.01, 95.86)),
    (30.61, 95.82),
    s3d.arc(through=(29.74, 95.35), to=(29.45, 94.39)),
    (37.11, 21.52),
    s3d.arc(through=(36.98, 18.99), to=(36.07, 16.63)),
    (34.0, 13.04),
    s3d.arc(through=(31.04, 10.08), to=(INNER_BOTTOM_RADIUS, INNER_BOTTOM_HEIGHT)),
    (0.0, INNER_BOTTOM_HEIGHT),
])
s3d.revolve("RevolvedPart", RADIAL_SECTION)