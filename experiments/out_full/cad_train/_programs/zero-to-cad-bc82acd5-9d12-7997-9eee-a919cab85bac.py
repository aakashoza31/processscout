import sand3d as s3d

LENGTH = 80.0
HEIGHT = 30.0
BODY_DEPTH = 10.0
WALL_THICKNESS = 1.0
CHAMFER_SIZE = 0.5
SLOT_WIDTH = 2.0
SLOT_LENGTH = 8.0
SLOT_COUNT = 3
SLOT_SPACING = 4.0
HOLE_DIA = 4.0
HOLE_SPACING = 40.0
RIB_WIDTH = 6.0
RIB_DEPTH = 6.0
RIB_THICKNESS = 1.0

body = s3d.box("Body", LENGTH, HEIGHT, BODY_DEPTH)
s3d.chamfer(body, CHAMFER_SIZE, angle=30)
cavity = s3d.at(s3d.box("Cavity", LENGTH - 2 * WALL_THICKNESS, HEIGHT - 2 * WALL_THICKNESS, BODY_DEPTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
end_frame = s3d.Frame((LENGTH / 2, 0, BODY_DEPTH / 2), normal=(-1, 0, 0), up=(0, 0, 1))
slot_profile = s3d.rect(SLOT_WIDTH, SLOT_LENGTH)
slot = s3d.extrude("Slot", slot_profile, BODY_DEPTH, on=end_frame)
slot_frames = s3d.grid(1, SLOT_COUNT, 0, SLOT_SPACING, on=end_frame.move(y=-SLOT_SPACING))
s3d.cut(body, s3d.at(slot, on=slot_frames))
s3d.hole(body, HOLE_DIA, on=s3d.grid(2, 1, HOLE_SPACING, 0).move(z=BODY_DEPTH))
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_DEPTH, RIB_THICKNESS), z=BODY_DEPTH - WALL_THICKNESS - RIB_THICKNESS)
s3d.join(body, rib)