import sand3d as s3d

OVERALL_WIDTH = 70.0
OVERALL_HEIGHT = 50.0
THICKNESS = 8.0
CHAMFER = 1.0
HOLE_DIAMETER = 3.0
HOLE_SPACING = 12.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_THICKNESS = 2.0
RIB_COUNT = 3
SENSOR_SLOT_WIDTH = 30.0
SENSOR_SLOT_HEIGHT = 20.0

base = s3d.extrude("SensorMountBracket", s3d.rect(OVERALL_WIDTH, OVERALL_HEIGHT, chamfer=CHAMFER), THICKNESS)
slot = s3d.extrude("SensorSlot", s3d.rect(SENSOR_SLOT_WIDTH, SENSOR_SLOT_HEIGHT, chamfer=CHAMFER), THICKNESS)
s3d.cut(base, slot)
rib_spacing = (OVERALL_WIDTH - RIB_WIDTH) / (RIB_COUNT - 1)
ribs = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_THICKNESS), x=0, y=-OVERALL_HEIGHT / 2 + RIB_HEIGHT / 2)
ribs = s3d.at(ribs, on=s3d.grid(RIB_COUNT, 1, rib_spacing))
s3d.join(base, ribs)
holes = s3d.grid(3, 3, HOLE_SPACING, HOLE_SPACING).move(y=OVERALL_HEIGHT / 2, z=THICKNESS / 2).turn(rx=90)
s3d.hole(base, HOLE_DIAMETER, on=holes)
