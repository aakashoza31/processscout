import sand3d as s3d

TOTAL_LENGTH = 80.0
SEGMENT_COUNT = 10
START_RADIUS = 7.5
END_RADIUS = 30.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 4.0
CHAMFER_DISTANCE = 1.0

body = s3d.revolve("MainBody", [(0, 0), (START_RADIUS, 0), (END_RADIUS, TOTAL_LENGTH), (0, TOTAL_LENGTH)])
rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT, chamfer=CHAMFER_DISTANCE), RIB_THICKNESS)
frames = s3d.ring(4, 0, start=0)
for i in range(SEGMENT_COUNT):
    z = TOTAL_LENGTH * (i + 0.5) / SEGMENT_COUNT
    radius = START_RADIUS + (END_RADIUS - START_RADIUS) * (i + 0.5) / SEGMENT_COUNT
    copies = s3d.at(s3d.copy(rib), x=radius + RIB_THICKNESS / 2, z=z, on=frames)
    body = s3d.join(body, copies)