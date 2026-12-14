import sand3d as s3d
LEG_LENGTH_X = 80.0
LEG_LENGTH_Y = 60.0
THICKNESS = 10.0
INNER_FILLET_RADIUS = 10.0
HOLE_CLEARANCE_DIAMETER = 6.0
CBORE_DIAMETER = 10.0
CBORE_DEPTH = 5.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 5.0
RIB_OFFSET = 0.0
SLOT_WIDTH = 15.0
SLOT_HEIGHT = 5.0
SLOT_DEPTH = 5.0

outline = [(-40, -22.5), (40, -22.5), (40, -12.5), (-20, -12.5), s3d.arc(center=(-20, -2.5), r=INNER_FILLET_RADIUS, start=180, end=270), (-30, 37.5), (-40, 37.5)]
bracket = s3d.extrude("Bracket", s3d.poly(outline), THICKNESS)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, LEG_LENGTH_Y - 2 * THICKNESS, RIB_HEIGHT), x=-LEG_LENGTH_X / 2 + THICKNESS / 2, y=THICKNESS / 2 + RIB_OFFSET - 22.5, z=THICKNESS)
centres = [(0, THICKNESS / 2 - 22.5), (-LEG_LENGTH_X / 2 + THICKNESS / 2, LEG_LENGTH_Y / 2 - 22.5)]
s3d.hole(bracket, HOLE_CLEARANCE_DIAMETER, on=centres)
s3d.hole(bracket, HOLE_CLEARANCE_DIAMETER, on=centres, cbore=(CBORE_DIAMETER, CBORE_DEPTH))