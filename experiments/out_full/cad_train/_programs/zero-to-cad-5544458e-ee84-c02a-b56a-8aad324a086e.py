import sand3d as s3d

LEG_LONG = 80.0
LEG_SHORT = 60.0
THICKNESS = 6.0
HEIGHT = 20.0
RIB_HEIGHT = 15.0
RIB_THICKNESS = 4.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 4.0
HOLE_SPACING = 20.0
CHAMFER = 0.8
GUSSET_THICKNESS = 3.0

bracket = s3d.extrude("LBracket", s3d.poly([(0, 0), (LEG_LONG, 0), (LEG_LONG, THICKNESS), (THICKNESS, THICKNESS), (THICKNESS, LEG_SHORT), (0, LEG_SHORT)]), HEIGHT)
bracket = s3d.at(bracket, x=-LEG_LONG / 2, y=-LEG_SHORT / 2)
s3d.chamfer(bracket, CHAMFER, edges="top")
gusset = s3d.extrude("Gusset", s3d.poly([(0, 0), (LEG_LONG / 2 - THICKNESS, 0), (0, LEG_SHORT / 2 - THICKNESS)]), GUSSET_THICKNESS)
gusset = s3d.at(gusset, x=THICKNESS - LEG_LONG / 2, y=THICKNESS - LEG_SHORT / 2, z=HEIGHT)
s3d.join(bracket, gusset)