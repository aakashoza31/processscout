import sand3d as s3d

FLANGE_LENGTH = 80.0
FLANGE_WIDTH = 40.0
FLANGE_THICKNESS = 5.0
POCKET_LENGTH = 30.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 3.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 25.0
EDGE_CHAMFER = 2.0
TOP_FILLET = 1.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 10.0
RIB_SPACING = 20.0

flange = s3d.at(s3d.extrude("Flange", s3d.poly([(-38, -20), (38, -20), (40, -18), (40, 18), (38, 20), (-38, 20), (-40, 18), (-40, -18)]), FLANGE_THICKNESS), z=RIB_HEIGHT)
bump = s3d.at(s3d.cylinder("EdgeBump", POCKET_WIDTH, FLANGE_THICKNESS), y=FLANGE_WIDTH / 2 - POCKET_WIDTH / 2, z=RIB_HEIGHT)
s3d.join(flange, bump)
s3d.pocket(flange, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH)
s3d.hole(flange, HOLE_DIAMETER, on=s3d.grid(3, 1, HOLE_SPACING))
ribs = s3d.at(s3d.box("BottomRib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT), on=s3d.grid(2, 1, RIB_SPACING))
s3d.join(flange, ribs)
s3d.soften(flange, TOP_FILLET)
