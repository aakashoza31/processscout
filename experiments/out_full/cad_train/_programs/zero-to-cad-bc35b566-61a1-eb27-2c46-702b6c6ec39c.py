import sand3d as s3d

KNOB_WIDTH = 50.0
KNOB_DEPTH = 20.0
KNOB_HEIGHT = 30.0
WALL_THICKNESS = 2.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 4.0
RIB_SPACING = 8.0
HOLE_DIAMETER = 8.0
TOP_FILLET_RADIUS = 3.0
CHAMFER_DISTANCE = 0.5
SIDE_NOTCH_WIDTH = 6.0
SIDE_NOTCH_HEIGHT = 10.0

notch_depth = WALL_THICKNESS * 0.5
available_width = KNOB_WIDTH - 2 * WALL_THICKNESS
num_ribs = int((available_width - RIB_WIDTH) // RIB_SPACING) + 1
start_x = -available_width / 2 + RIB_WIDTH / 2

solid = s3d.extrude("Knob", s3d.rect(KNOB_WIDTH, KNOB_DEPTH, r=TOP_FILLET_RADIUS), KNOB_HEIGHT)
s3d.chamfer(solid, CHAMFER_DISTANCE, edges="bottom")
interior = s3d.at(s3d.extrude("Interior", s3d.rect(KNOB_WIDTH - 2 * WALL_THICKNESS, KNOB_DEPTH - 2 * WALL_THICKNESS, r=TOP_FILLET_RADIUS), KNOB_HEIGHT), z=WALL_THICKNESS)
s3d.cut(solid, interior)
s3d.hole(solid, HOLE_DIAMETER)
notches = s3d.at(s3d.box("Notch", notch_depth, SIDE_NOTCH_WIDTH, SIDE_NOTCH_HEIGHT), x=KNOB_WIDTH / 2 - notch_depth / 2, z=KNOB_HEIGHT / 2)
other_notch = s3d.transform(s3d.copy(notches), mirror="x")
s3d.cut(solid, notches, other_notch)
rib_tool = s3d.at(s3d.box("Rib groove", RIB_WIDTH, KNOB_DEPTH - 2 * WALL_THICKNESS, RIB_HEIGHT), z=KNOB_HEIGHT - RIB_HEIGHT)
rib_frames = s3d.grid(num_ribs, 1, RIB_SPACING).move(x=start_x)
s3d.cut(solid, s3d.at(rib_tool, on=rib_frames))