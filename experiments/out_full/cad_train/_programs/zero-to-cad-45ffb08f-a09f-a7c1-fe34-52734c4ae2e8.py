import sand3d as s3d

CLAMP_WIDTH = 70.0
CLAMP_DEPTH = 15.0
CLAMP_HEIGHT = 10.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 4.0
EDGE_MARGIN = 5.0
RIB_COUNT = 4
RIB_SPACING = (CLAMP_WIDTH - 2 * EDGE_MARGIN) / RIB_COUNT
CHAMFER_DISTANCE = 0.8
HOLE_1_POSITION = 15.0
HOLE_2_POSITION = 55.0
HOLE_DIAMETER = 3.0
CBORE_DIAMETER = 6.0
CBORE_DEPTH = 4.0

clamp = s3d.extrude("Clamp", s3d.rect(CLAMP_WIDTH, CLAMP_DEPTH), CLAMP_HEIGHT)
rib_frames = [s3d.Frame((-22.5, 0, 0)), s3d.Frame((-7.5, 0, 0)), s3d.Frame((7.5, 0, 0)), s3d.Frame((22.5, 0, 0))]
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, CLAMP_DEPTH, RIB_HEIGHT), on=rib_frames, z=CLAMP_HEIGHT)
s3d.join(clamp, ribs)
s3d.hole(clamp, HOLE_DIAMETER, on=[s3d.Frame((-20, 0, 0), normal=(0, 1, 0)), s3d.Frame((20, 0, 0), normal=(0, 1, 0))], cbore=(CBORE_DIAMETER, CBORE_DEPTH))