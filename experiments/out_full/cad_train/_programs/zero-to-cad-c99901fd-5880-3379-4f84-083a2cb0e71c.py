import sand3d as s3d
OUTER_SIZE = 80.0
THICKNESS = 6.0
CORNER_RADIUS = 5.0
CAVITY_WIDTH = 40.0
CAVITY_DEPTH = 40.0
HOLE_DIAMETER = 4.0
CBORE_DIAMETER = 7.0
CBORE_DEPTH = 3.0
HOLE_OFFSET = 10.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 3.0
plate = s3d.extrude("BasePlate", s3d.rect(OUTER_SIZE, OUTER_SIZE, r=CORNER_RADIUS), THICKNESS)
s3d.cut(plate, s3d.at(s3d.box("CavityCutter", CAVITY_WIDTH, CAVITY_DEPTH, THICKNESS + RIB_HEIGHT + 4.0), z=-2.0))
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, OUTER_SIZE, RIB_HEIGHT), z=THICKNESS - 0.01)
ribs = [s3d.copy(rib), s3d.at(s3d.copy(rib), x=OUTER_SIZE / 2 - RIB_WIDTH / 2), s3d.at(s3d.copy(rib), x=-OUTER_SIZE / 2 + RIB_WIDTH / 2), s3d.at(s3d.copy(rib), y=OUTER_SIZE / 2 - RIB_WIDTH / 2), s3d.at(s3d.copy(rib), y=-OUTER_SIZE / 2 + RIB_WIDTH / 2)]
s3d.delete(rib)
s3d.join(plate, *ribs)