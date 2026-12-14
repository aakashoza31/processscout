import sand3d as s3d

LENGTH = 80.0
HEIGHT = 40.0
FLANGE_WIDTH = 20.0
WEB_THICKNESS = 4.0
FLANGE_THICKNESS = 6.0
NUM_SECTIONS = 5
SECTION_SPACING = LENGTH / (NUM_SECTIONS + 1)
CUT_THICKNESS = 0.5
CUT_WIDTH = 2.0
CUT_DEPTH = HEIGHT + 2 * FLANGE_THICKNESS
CHAMFER_SIZE = 0.5

profile = s3d.poly([(-FLANGE_WIDTH, -FLANGE_THICKNESS / 2), (-WEB_THICKNESS / 2, -FLANGE_THICKNESS / 2), (-WEB_THICKNESS / 2, -HEIGHT / 2), (WEB_THICKNESS / 2, -HEIGHT / 2), (WEB_THICKNESS / 2, -FLANGE_THICKNESS / 2), (FLANGE_WIDTH, -FLANGE_THICKNESS / 2), (FLANGE_WIDTH, FLANGE_THICKNESS / 2), (WEB_THICKNESS / 2, FLANGE_THICKNESS / 2), (WEB_THICKNESS / 2, HEIGHT / 2), (-WEB_THICKNESS / 2, HEIGHT / 2), (-WEB_THICKNESS / 2, FLANGE_THICKNESS / 2), (-FLANGE_WIDTH, FLANGE_THICKNESS / 2)])
beam = s3d.extrude("Beam", profile, LENGTH, both=True)
beam = s3d.transform(beam, x=LENGTH / 2, rx=90, rz=90)
s3d.chamfer(beam, CHAMFER_SIZE)
cutter = s3d.box("Cut", CUT_THICKNESS, CUT_WIDTH, CUT_DEPTH)
frames = s3d.grid(NUM_SECTIONS, 1, SECTION_SPACING).move(x=0).move(y=0).move(z=0)
frames = [f.move(x=(i - (NUM_SECTIONS - 1) / 2) * SECTION_SPACING) for i, f in enumerate(frames)]
cutter = s3d.at(cutter, x=0, y=0, z=0)
s3d.cut(beam, s3d.at(cutter, on=frames))