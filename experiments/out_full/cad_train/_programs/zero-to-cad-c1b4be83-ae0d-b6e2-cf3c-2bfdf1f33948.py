import sand3d as s3d

WIDTH = 80.0
HEIGHT = 50.0
THICKNESS = 6.0
CHAMFER_SIZE = 1.0
MARGIN = 5.0
SLOT_PITCH_X = 12.0
SLOT_PITCH_Y = 15.0
OVAL_WIDTH = 8.0
OVAL_HEIGHT = 12.0
HOLE_DIAMETER = 4.0
HOLE_MARGIN = 8.0
RIB_WIDTH = WIDTH - 20.0
RIB_HEIGHT = 5.0
RIB_DEPTH = 2.0
FILLET_RADIUS = 0.3

plate = s3d.at(s3d.extrude("plate", s3d.rect(WIDTH, HEIGHT), THICKNESS), z=RIB_DEPTH)
s3d.chamfer(plate, CHAMFER_SIZE)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_MARGIN, 2 * HOLE_MARGIN).move(z=RIB_DEPTH))
slot_profile = s3d.ellipse(OVAL_WIDTH, OVAL_HEIGHT)
slot_frames = [s3d.Frame((-23, -20, 2)), s3d.Frame((-11, -20, 2)), s3d.Frame((1, -20, 2)), s3d.Frame((13, -20, 2)), s3d.Frame((25, -20, 2)), s3d.Frame((-29, -5, 2)), s3d.Frame((-17, -5, 2)), s3d.Frame((-5, -5, 2)), s3d.Frame((7, -5, 2)), s3d.Frame((19, -5, 2)), s3d.Frame((31, -5, 2)), s3d.Frame((-23, 10, 2)), s3d.Frame((-11, 10, 2)), s3d.Frame((1, 10, 2)), s3d.Frame((13, 10, 2)), s3d.Frame((25, 10, 2))]
slot_tool = s3d.extrude("oval slot cutter", slot_profile, THICKNESS + 2 * CHAMFER_SIZE + RIB_DEPTH)
s3d.cut(plate, s3d.at(slot_tool, on=slot_frames))
rib = s3d.box("back rib", RIB_WIDTH, RIB_HEIGHT, RIB_DEPTH)
s3d.join(plate, rib)