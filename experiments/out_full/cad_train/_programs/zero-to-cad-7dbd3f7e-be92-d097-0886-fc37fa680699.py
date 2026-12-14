import sand3d as s3d

BEAM_WIDTH = 80.0
FLANGE_THICKNESS = 15.0
WEB_HEIGHT = 40.0
WEB_THICKNESS = 8.0
SLOT_WIDTH = 30.0
SLOT_DEPTH = 12.0
LENGTH = 100.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 20.0
CHAMFER_SIZE = 1.0
ARC_OFFSET = 5.0

profile = s3d.poly([
    (0, 0), (BEAM_WIDTH, 0), (BEAM_WIDTH, FLANGE_THICKNESS), (55, 15),
    s3d.spline([(55, 15), (58.5, 17), (60, 25), (60, 35)]),
    (25, 55),
    s3d.spline([(25, 55), (22, 53), (20, 45), (20, 35)]),
    (0, FLANGE_THICKNESS)
])
beam = s3d.extrude("beam", profile, LENGTH)
s3d.chamfer(beam, CHAMFER_SIZE, angle=30)
s3d.pocket(beam, s3d.rect(SLOT_WIDTH, SLOT_DEPTH), depth=SLOT_DEPTH,
           on=s3d.Frame((BEAM_WIDTH / 2, FLANGE_THICKNESS + WEB_HEIGHT - SLOT_DEPTH / 2, LENGTH)))
s3d.hole(beam, HOLE_DIAMETER,
         on=[s3d.Frame((0, FLANGE_THICKNESS / 2, z), normal=(1, 0, 0), up=(0, 0, 1)) for z in (10, 30, 50, 70, 90)])