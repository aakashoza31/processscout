import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 60.0
LENGTH = 100.0
RIB_HEIGHT = 10.0
RIB_WIDTH = 8.0
RIB_COUNT = 6
TOP_CHAMFER = 2.0

shell = s3d.revolve("Shell", [(OUTER_DIAMETER / 2, 0), (OUTER_DIAMETER / 2, LENGTH - TOP_CHAMFER), (OUTER_DIAMETER / 2 - TOP_CHAMFER, LENGTH), (INNER_DIAMETER / 2, LENGTH), (INNER_DIAMETER / 2, 0)])
shell = s3d.at(shell, z=0)
ribs = s3d.box("Ribs", RIB_HEIGHT, RIB_WIDTH, LENGTH)
ribs = s3d.at(ribs, on=s3d.ring(RIB_COUNT, OUTER_DIAMETER / 2 + RIB_HEIGHT / 2 - 0.2))
s3d.join(shell, ribs)
