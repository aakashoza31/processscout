import sand3d as s3d

FLANGE_THICKNESS = 8.0
STEM_HEIGHT = 50.0
STEM_WIDTH = 20.0
FLANGE_WIDTH = 70.0
FILLET_RADIUS = 2.0

part = s3d.extrude("T flange", s3d.poly([(-FLANGE_WIDTH / 2, 19), (FLANGE_WIDTH / 2, 19), (FLANGE_WIDTH / 2, 27), (-FLANGE_WIDTH / 2, 27), (-FLANGE_WIDTH / 2, 19), (STEM_WIDTH / 2, 19), (STEM_WIDTH / 2, -27), (-STEM_WIDTH / 2, -27), (-STEM_WIDTH / 2, 19)]), FLANGE_THICKNESS)
s3d.fillet(part, FILLET_RADIUS, edges="top")