import sand3d as s3d

OUTER_RADIUS = 6.67
BODY_DEPTH = 5.08
POCKET_RADIUS = 4.4
POCKET_DEPTH = 3.556
BORE_RADIUS = 1.778
SEGMENTS = 6

hex_frame = s3d.Frame().turn(rz=90)
pocket_frame = s3d.Frame((0, 0, BODY_DEPTH)).turn(rz=90)
body = s3d.extrude("Hexagonal part", s3d.polygon(SEGMENTS, OUTER_RADIUS * 2), BODY_DEPTH, on=hex_frame)
s3d.pocket(body, s3d.polygon(SEGMENTS, POCKET_RADIUS * 2), depth=POCKET_DEPTH, on=pocket_frame)
s3d.hole(body, BORE_RADIUS * 2)