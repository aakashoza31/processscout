import sand3d as s3d

JAW_LENGTH = 80.0
JAW_WIDTH = 30.0
JAW_THICKNESS = 10.0
RIB_DIAMETER = 6.0
WAVE_AMPLITUDE = 2.0
WAVE_PERIODS = 2.0
FILLET_RADIUS = 1.0
HOLE_DIA = 5.0
HOLE_OFFSET = 15.0
SLOT_WIDTH = 10.0
SLOT_MARGIN = 5.0

base = s3d.box("jaw", JAW_LENGTH, JAW_WIDTH, JAW_THICKNESS)
s3d.cut(base, s3d.box("slot cutter", JAW_LENGTH - 2 * SLOT_MARGIN, SLOT_WIDTH, JAW_THICKNESS + 2 * JAW_THICKNESS))
holes = [s3d.Frame((x, y, JAW_THICKNESS / 2), normal=(0, 1 if y > 0 else -1, 0), up=(0, 0, 1)) for x in (-JAW_LENGTH / 2 + HOLE_OFFSET, JAW_LENGTH / 2 - HOLE_OFFSET) for y in (-JAW_WIDTH / 2, JAW_WIDTH / 2)]
s3d.hole(base, HOLE_DIA, on=holes, depth=JAW_WIDTH)
s3d.chamfer(base, FILLET_RADIUS, angle=30)
rib_y = JAW_WIDTH / 2 - RIB_DIAMETER / 2 - 2.0
rib_path = s3d.spline([(-JAW_LENGTH / 2, rib_y, JAW_THICKNESS / 2 + WAVE_AMPLITUDE), (-30, rib_y, JAW_THICKNESS / 2), (-20, rib_y, JAW_THICKNESS / 2 - WAVE_AMPLITUDE), (-10, rib_y, JAW_THICKNESS / 2), (0, rib_y, JAW_THICKNESS / 2 + WAVE_AMPLITUDE), (10, rib_y, JAW_THICKNESS / 2), (20, rib_y, JAW_THICKNESS / 2 - WAVE_AMPLITUDE), (30, rib_y, JAW_THICKNESS / 2), (JAW_LENGTH / 2, rib_y, JAW_THICKNESS / 2 + WAVE_AMPLITUDE)], tangents=((1, 0, 0), (1, 0, 0)))
rib = s3d.wire("wavy rib", rib_path, RIB_DIAMETER)
s3d.join(base, rib)