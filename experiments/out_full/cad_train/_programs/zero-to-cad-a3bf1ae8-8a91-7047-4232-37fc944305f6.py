import sand3d as s3d

WIDTH = 70.0
DEPTH = 15.0
HEIGHT = 8.0
WALL = 1.5
FILLET_RADIUS = 1.2
SLOT_WIDTH = 20.0
SLOT_LENGTH = 10.0
SLOT_DEPTH = 4.0
HOLE_DIAMETER = 3.0
CBORE_DIAMETER = 5.5
CBORE_DEPTH = 3.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 2.0
RIB_SPACING = 6.0
RIB_OFFSET = 2.0

bracket = s3d.box("Bracket", WIDTH, DEPTH, HEIGHT)
s3d.fillet(bracket, FILLET_RADIUS, edges="top")
s3d.pocket(bracket, s3d.rect(SLOT_WIDTH, SLOT_LENGTH), depth=SLOT_DEPTH, on=bracket.face("top"))
s3d.hole(bracket, HOLE_DIAMETER, on=[(-15, 0), (15, 0)], cbore=(CBORE_DIAMETER, CBORE_DEPTH))
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_OFFSET, RIB_HEIGHT), on=s3d.grid(12, 1, RIB_SPACING).move(y=DEPTH / 2 + RIB_OFFSET / 2), z=(HEIGHT - RIB_HEIGHT) / 2)
s3d.join(bracket, ribs)