import sand3d as s3d

CENTRAL_RADIUS = 12.0
BODY_HEIGHT = 30.0
LUG_LENGTH = 25.0
LUG_THICKNESS = 8.0
HOLE_DIAMETER = 5.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.8
OFFSET = CENTRAL_RADIUS - LUG_THICKNESS / 2.0

body = s3d.cylinder("central body", CENTRAL_RADIUS * 2, BODY_HEIGHT)
profile = s3d.rect(LUG_THICKNESS, LUG_LENGTH, r=FILLET_RADIUS)
lug = s3d.extrude("lug", profile, BODY_HEIGHT)
s3d.chamfer(lug, CHAMFER_DISTANCE, edges="top bottom", angle=28.65)
lugs = [
    s3d.at(s3d.copy(lug), x=OFFSET),
    s3d.at(s3d.copy(lug), x=-OFFSET),
    s3d.at(s3d.copy(lug), y=OFFSET, rz=90),
    s3d.at(s3d.copy(lug), y=-OFFSET, rz=-90),
]
s3d.delete(lug)
s3d.join(body, lugs)