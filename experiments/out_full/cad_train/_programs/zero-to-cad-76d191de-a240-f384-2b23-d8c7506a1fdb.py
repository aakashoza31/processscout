import sand3d as s3d

LEG_LENGTH_VERTICAL = 60.0
LEG_LENGTH_HORIZONTAL = 80.0
LEG_WIDTH = 20.0
THICKNESS = 8.0
KEYHOLE_DIAMETER = 12.0
KEYHOLE_SLOT_WIDTH = 6.0
KEYHOLE_SLOT_LENGTH = 20.0
KEYHOLE_MARGIN = 12.0
RIB_HEIGHT = 8.0

plate = s3d.extrude("L plate", s3d.poly([(-40, -30), (40, -30), (40, -10), (-20, -10), (-20, 30), (-40, 30)]), THICKNESS)
rib = s3d.at(s3d.extrude("triangular rib", s3d.poly([(40, -30), (40, -10), (-40, 30)]), RIB_HEIGHT), z=4)
s3d.join(plate, rib)
s3d.hole(plate, KEYHOLE_DIAMETER, on=(28, -20))
slot = s3d.at(s3d.extrude("slot cutter", s3d.rect(KEYHOLE_SLOT_WIDTH, KEYHOLE_SLOT_LENGTH), THICKNESS), x=28, y=-2)
s3d.cut(plate, slot)