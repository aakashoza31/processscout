import sand3d as s3d

WIDTH = 80.0
DEPTH = 30.0
HEIGHT = 12.0
RADIUS_FILLET = 2.0
RIB_WIDTH = 6.0
RIB_THICKNESS = 2.0
RIB_SPACING = 14.0
RIB_COUNT = 4
RIB_HEIGHT = 4.0
INSERT_DIAMETER = 6.0
INSERT_CBORE_DIAMETER = 10.0
INSERT_CBORE_DEPTH = 4.0
LID_HOLE_DIAMETER = 3.5
LID_HOLE_CBORE_DIAMETER = 6.0
LID_HOLE_CBORE_DEPTH = 3.0

base = s3d.at(s3d.box("Base", WIDTH, DEPTH, HEIGHT), y=2.0)
s3d.fillet(base, RADIUS_FILLET, edges="top")
rib = s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS)
ribs = [s3d.at(s3d.copy(rib), x=x, y=-14.99, z=5.0) for x in (-33.0, -19.0, -5.0, 9.0)]
s3d.join(base, ribs)
insert_frame = s3d.Frame((0, 17.0, 6.0), normal=(0, 1, 0), up=(0, 0, 1))
s3d.hole(base, INSERT_DIAMETER, on=insert_frame, cbore=(INSERT_CBORE_DIAMETER, INSERT_CBORE_DEPTH))
lid_frames = [s3d.Frame((-20.0, -13.0, HEIGHT), normal=(0, 0, 1)), s3d.Frame((20.0, -13.0, HEIGHT), normal=(0, 0, 1))]
s3d.hole(base, LID_HOLE_DIAMETER, on=lid_frames, depth=HEIGHT + RIB_HEIGHT + 2 * RADIUS_FILLET, cbore=(LID_HOLE_CBORE_DIAMETER, LID_HOLE_CBORE_DEPTH))