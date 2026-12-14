import sand3d as s3d

RAIL_LENGTH = 80
START_WIDTH = 30
END_WIDTH = 20
RAIL_HEIGHT = 15
HOLE_DIAMETER = 8
FILLET_RADIUS = 0.5
SLOT_WIDTH = 5
SLOT_DEPTH = 4
RIB_THICKNESS = 3

bottom = s3d.at(s3d.rect(START_WIDTH, RAIL_HEIGHT), z=0)
top = s3d.at(s3d.rect(END_WIDTH, RAIL_HEIGHT), z=RAIL_LENGTH)
rail = s3d.loft("Rail", bottom, top)
s3d.chamfer(rail, FILLET_RADIUS, edges="start end", angle=45)
s3d.hole(rail, HOLE_DIAMETER)
rib = s3d.at(s3d.box("Rib", START_WIDTH - 2, RIB_THICKNESS, RAIL_LENGTH), y=RAIL_HEIGHT / 2 - RIB_THICKNESS / 2)
s3d.join(rail, rib)
slots = s3d.at(s3d.box("Side slots", SLOT_DEPTH + FILLET_RADIUS * 4, SLOT_WIDTH, RAIL_HEIGHT / 2), z=RAIL_LENGTH / 2 + RAIL_HEIGHT / 4)
s3d.cut(rail, s3d.transform(s3d.copy(slots), x=-9.5), s3d.transform(slots, x=9.5))