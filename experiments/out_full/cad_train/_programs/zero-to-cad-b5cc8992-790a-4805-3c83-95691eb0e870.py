import sand3d as s3d

OUTER_DIAMETER = 30.0
LEG_LENGTH = 80.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 30.0
SLOT_DEPTH = 10.0
PILOT_HOLE_DIA = 4.0
PILOT_HOLE_OFFSET = 12.0

leg_z = s3d.at(s3d.cylinder("Leg Z", OUTER_DIAMETER, LEG_LENGTH), z=0)
leg_y = s3d.transform(s3d.cylinder("Leg Y", OUTER_DIAMETER, LEG_LENGTH), rx=90, y=LEG_LENGTH / 2, z=LEG_LENGTH / 2)
leg = s3d.join(leg_z, leg_y)
slot = s3d.at(s3d.box("Slot cutter", SLOT_WIDTH, SLOT_LENGTH, SLOT_DEPTH), x=OUTER_DIAMETER / 2 - SLOT_DEPTH / 2, y=-SLOT_LENGTH / 2, z=LEG_LENGTH / 2 - SLOT_DEPTH / 2)
s3d.cut(leg, slot)
s3d.hole(leg, PILOT_HOLE_DIA, on=(PILOT_HOLE_OFFSET, 0))