import sand3d as s3d

OUTER_HEX_RADIUS = 7.48
POCKET_HEX_RADIUS = 6.4
BORE_RADIUS = 3.37
BODY_HEIGHT = 6.477
POCKET_DEPTH = 2.54
HEX_SIDES = 6

body = s3d.extrude("Hex body", s3d.polygon(HEX_SIDES, OUTER_HEX_RADIUS * 2), BODY_HEIGHT)
body = s3d.at(body, rz=30)
s3d.hole(body, BORE_RADIUS * 2)
pocket = s3d.extrude("Hex pocket cutter", s3d.polygon(HEX_SIDES, POCKET_HEX_RADIUS * 2), POCKET_DEPTH + 1)
pocket = s3d.at(pocket, z=BODY_HEIGHT - POCKET_DEPTH, rz=30)
s3d.cut(body, pocket)