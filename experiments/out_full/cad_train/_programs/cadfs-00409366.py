import sand3d as s3d

INNER_RADIUS = 11.0
OUTER_RADIUS = 14.0
HEIGHT = 8.0
ARC_MID_RADIUS = 13.3
ARC_MID_HEIGHT = 4.0
ARC_END_OFFSET = 0.139

profile = s3d.poly([
    (INNER_RADIUS, 0),
    (OUTER_RADIUS, 0),
    (OUTER_RADIUS, ARC_END_OFFSET),
    s3d.arc(center=(24.3, ARC_MID_HEIGHT), r=11.0, start=200.55, end=159.45),
    (OUTER_RADIUS, HEIGHT),
    (INNER_RADIUS, HEIGHT),
])
part = s3d.revolve("RevolvedSolid", profile)