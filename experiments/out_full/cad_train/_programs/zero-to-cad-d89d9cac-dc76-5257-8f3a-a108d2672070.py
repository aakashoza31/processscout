import sand3d as s3d

FLANGE_LENGTH = 80.0
FLANGE_WIDTH = 50.0
FLANGE_THICKNESS = 10.0
RECESS_LENGTH = 30.0
RECESS_WIDTH = 20.0
RECESS_DEPTH = 6.0
HOLE_DIAMETER = 9.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 15.0
CHAMFER_SIZE = 1.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 3.0
RIB_SPACING = 15.0
RIB_MARGIN = 5.0
FILLET_SIZE = 0.5
CUTTER_EXTRA = CHAMFER_SIZE + FILLET_SIZE + 1.0

base = s3d.extrude("Flange", s3d.rect(FLANGE_LENGTH, FLANGE_WIDTH), FLANGE_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, edges="side")
rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, FLANGE_WIDTH - 2 * RIB_MARGIN), RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.grid(6, 1, RIB_SPACING), z=-RIB_HEIGHT)
s3d.join(base, ribs)
s3d.pocket(base, s3d.rect(RECESS_LENGTH, RECESS_WIDTH, chamfer=CHAMFER_SIZE), depth=RECESS_DEPTH, on=base.face("top"))
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(3, 2, HOLE_SPACING_X, HOLE_SPACING_Y))
s3d.fillet(base, FILLET_SIZE, edges="side")
s3d.transform(base, z=RIB_HEIGHT)