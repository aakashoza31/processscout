import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 40.0
BRACKET_THICKNESS = 5.0
CHAMFER_SIZE = 0.5
HINGE_HOLE_DIA = 10.0
BLIND_HOLE_DIA = 6.0
BLIND_HOLE_DEPTH = 4.0
RIB_COUNT = 4
RIB_WIDTH = 6.0
RIB_HEIGHT = 3.0

rib_spacing = BRACKET_WIDTH / (RIB_COUNT + 1)
union_overlap = 0.001
plate = s3d.at(s3d.box("Bracket", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_THICKNESS), z=3.0)
s3d.chamfer(plate, CHAMFER_SIZE, edges="bottom")
ribs = s3d.at(
    s3d.box("Rib", BRACKET_LENGTH, RIB_WIDTH, RIB_HEIGHT + union_overlap),
    on=s3d.grid(1, RIB_COUNT, 0, rib_spacing).move(z=0),
)
s3d.join(plate, ribs)
s3d.hole(plate, HINGE_HOLE_DIA, on=s3d.Frame((-BRACKET_LENGTH / 2 + BRACKET_THICKNESS / 2, 0, 3.0)))
blind_frames = s3d.grid(2, 2, BRACKET_LENGTH / 3, BRACKET_WIDTH / 3).move(z=0).turn(rx=180)
s3d.hole(plate, BLIND_HOLE_DIA, depth=BLIND_HOLE_DEPTH, on=blind_frames)
