import sand3d as s3d

OUTER_HALF = 10.0
CORNER_RADIUS = 1.5
BORE_RADIUS = 2.5
SLOT_OUTER = 3.1
SLOT_NECK = 3.6
SLOT_SHOULDER = 5.63
SLOT_END = 6.53
EXTRUSION_LENGTH = 260.0

body = s3d.extrude("ExtrudedProfile", s3d.rect(2 * OUTER_HALF, 2 * OUTER_HALF, r=CORNER_RADIUS), EXTRUSION_LENGTH)
s3d.hole(body, 2 * BORE_RADIUS)
neck_depth = SLOT_END - SLOT_SHOULDER
shoulder_depth = SLOT_SHOULDER - SLOT_OUTER
neck = s3d.extrude("slot neck tool", s3d.rect(SLOT_NECK - SLOT_OUTER, neck_depth), EXTRUSION_LENGTH + 2)
neck = s3d.at(neck, x=0, y=OUTER_HALF - neck_depth / 2, z=-1)
shoulder = s3d.extrude("slot shoulder tool", s3d.rect(shoulder_depth, 2 * (SLOT_SHOULDER - SLOT_OUTER)), EXTRUSION_LENGTH + 2)
shoulder = s3d.at(shoulder, x=0, y=SLOT_OUTER + shoulder_depth / 2, z=-1)
tools = [neck, s3d.transform(s3d.copy(neck), rz=90), s3d.transform(s3d.copy(neck), rz=180), s3d.transform(s3d.copy(neck), rz=270), shoulder, s3d.transform(s3d.copy(shoulder), rz=90), s3d.transform(s3d.copy(shoulder), rz=180), s3d.transform(s3d.copy(shoulder), rz=270)]
s3d.cut(body, *tools)