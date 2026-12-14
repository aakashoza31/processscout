import sand3d as s3d

BAR_LENGTH = 500.0
BAR_WIDTH = 20.0
BAR_HEIGHT = 30.0
BAR_OFFSET = 25.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 10.0
RIB_OFFSET = 25.0
RIB_SPACING = 10.0
HOLE_END_OFFSET = 15.0
HOLE_RADIUS = 3.0
HOLE_DEPTH = BAR_HEIGHT

bar = s3d.box("bar", BAR_LENGTH, BAR_WIDTH, BAR_HEIGHT)
s3d.at(bar, z=BAR_OFFSET)
rib = s3d.box("upper ribs", BAR_LENGTH, RIB_HEIGHT, RIB_WIDTH)
s3d.at(rib, y=BAR_WIDTH / 2.0 + RIB_HEIGHT / 2.0, z=BAR_OFFSET + RIB_OFFSET)
s3d.join(bar, rib)
rib = s3d.box("upper rib", BAR_LENGTH, RIB_HEIGHT, RIB_WIDTH)
s3d.at(rib, y=BAR_WIDTH / 2.0 + RIB_HEIGHT / 2.0, z=BAR_OFFSET + RIB_OFFSET + RIB_WIDTH)
s3d.join(bar, rib)
rib = s3d.box("lower rib", BAR_LENGTH, RIB_HEIGHT, RIB_WIDTH)
s3d.at(rib, y=-BAR_WIDTH / 2.0 - RIB_HEIGHT / 2.0, z=BAR_OFFSET - RIB_WIDTH / 2.0)
s3d.join(bar, rib)
s3d.hole(bar, 2.0 * HOLE_RADIUS, on=[(-BAR_LENGTH / 2.0 + HOLE_END_OFFSET, 0), (BAR_LENGTH / 2.0 - HOLE_END_OFFSET, 0)], depth=HOLE_DEPTH)