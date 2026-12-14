import sand3d as s3d

BRACKET_WIDTH = 80.0
BRACKET_HEIGHT = 60.0
LEG_THICKNESS = 10.0
MATERIAL_THICKNESS = 5.0
CENTRAL_HOLE_DIA = 12.0
CHAMFER_DISTANCE = 2.0
MOUNT_HOLE_DIA = 6.0
MOUNT_HOLE_OFFSET = 15.0
NOTCH_WIDTH = 20.0
NOTCH_DEPTH = LEG_THICKNESS / 2
RIB_THICKNESS = MATERIAL_THICKNESS / 2

horizontal = s3d.extrude("horizontal leg", s3d.rect(BRACKET_WIDTH, LEG_THICKNESS), MATERIAL_THICKNESS)
vertical = s3d.extrude("vertical leg", s3d.rect(LEG_THICKNESS, BRACKET_HEIGHT), MATERIAL_THICKNESS)
base = s3d.join(horizontal, vertical)
s3d.chamfer(base, CHAMFER_DISTANCE)
s3d.hole(base, CENTRAL_HOLE_DIA, on=(LEG_THICKNESS / 2, LEG_THICKNESS / 2))
notch_h = s3d.at(s3d.extrude("horizontal notch", s3d.rect(NOTCH_WIDTH, NOTCH_DEPTH), MATERIAL_THICKNESS * 3), x=BRACKET_WIDTH / 2, y=LEG_THICKNESS / 2)
notch_v = s3d.at(s3d.extrude("vertical notch", s3d.rect(NOTCH_DEPTH, NOTCH_WIDTH), MATERIAL_THICKNESS * 3), x=LEG_THICKNESS / 2, y=BRACKET_HEIGHT / 2)
s3d.cut(base, notch_h, notch_v)
rib = s3d.at(s3d.extrude("rib", s3d.rect(LEG_THICKNESS, LEG_THICKNESS), RIB_THICKNESS), x=LEG_THICKNESS / 2, y=LEG_THICKNESS / 2)
s3d.join(base, rib)