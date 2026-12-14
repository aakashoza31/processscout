import sand3d as s3d

LENGTH = 80.0
BEAM_HEIGHT = 60.0
FLANGE_WIDTH = 40.0
THICKNESS = 5.0
SHELL_THICKNESS = 2.0
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 4.0
HOLE_SPACING = 12.0
NUM_HOLES = 3

section = s3d.poly([
    (0, -BEAM_HEIGHT / 2),
    (THICKNESS, -BEAM_HEIGHT / 2),
    (THICKNESS, -THICKNESS / 2),
    (FLANGE_WIDTH / 2, -THICKNESS / 2),
    (FLANGE_WIDTH / 2, THICKNESS / 2),
    (THICKNESS, THICKNESS / 2),
    (THICKNESS, BEAM_HEIGHT / 2),
    (0, BEAM_HEIGHT / 2),
    (-THICKNESS, BEAM_HEIGHT / 2),
    (-THICKNESS, THICKNESS / 2),
    (-FLANGE_WIDTH / 2, THICKNESS / 2),
    (-FLANGE_WIDTH / 2, -THICKNESS / 2),
    (-THICKNESS, -THICKNESS / 2),
    (-THICKNESS, -BEAM_HEIGHT / 2),
])
beam = s3d.extrude("beam", section, LENGTH)
s3d.chamfer(beam, CHAMFER_SIZE, edges="top bottom", angle=30)
hole_frames = s3d.grid(1, NUM_HOLES, 0, HOLE_SPACING).move(z=LENGTH / 2).turn(rx=90)
s3d.hole(beam, HOLE_DIAMETER, depth=BEAM_HEIGHT + 2 * SHELL_THICKNESS, on=hole_frames)